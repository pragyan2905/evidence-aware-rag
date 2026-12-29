"""Regression tests for the exported controlled-evaluation workflow."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research.utility_study.annotation_validation import get_dual_evaluation_targets
from research.utility_study.configs import DATA_DIR
from research.utility_study.evidence_variants import build_evidence_variants
from research.utility_study.experiments.run_controlled_evaluation import run_controlled_evaluation
from research.utility_study.experiments.run_evidence_ablation import run_evidence_ablation
from research.utility_study.statistical_analysis import binary_auprc
from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter, chunk_document_words


def jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


class UtilityEvaluationTests(unittest.TestCase):
    def test_equal_score_average_precision(self):
        for labels in ([0, 1], [1, 0]):
            self.assertEqual(binary_auprc(labels, [0.5, 0.5]), 0.5)

    def test_separate_pair_signoff(self):
        rows = [r for r in jsonl(DATA_DIR / "controlled_stress_canonical_draft.jsonl") if r["split"] == "dev"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixtures.jsonl"
            path.write_text("\n".join(json.dumps(dict(r, annotation_status="verified")) for r in rows))
            output = Path(tmp) / "result.json"
            with self.assertRaisesRegex(ValueError, "Unverified contrastive pair"):
                run_controlled_evaluation(path, output, split="dev", verifier_names=["E1"],
                                          pairs_path=DATA_DIR / "contrastive_pair_mapping_draft.json")
            self.assertFalse(output.exists())

    def test_explicit_chunk_sources(self):
        ev = [{"text": "The T321 expiry is 6 seconds.", "evidence_id": "A"},
              {"text": "The maximum SDU size is 9000 bytes.", "evidence_id": "B"}]
        vs = build_evidence_variants("Q", "C", ev[1]["text"], "\n\n".join(x["text"] for x in ev),
                                     ["A", "B"], source_chunks=ev)
        self.assertEqual(vs[1].source_chunk_ids, ["B"])
        self.assertEqual(vs[1].evidence_chunks, [ev[1]])
        self.assertEqual(vs[0].evidence_chunks, ev)

    def test_ambiguous_missing_punkt(self):
        with patch.dict("sys.modules", {"nltk.tokenize": None}):
            with self.assertRaisesRegex(RuntimeError, "Punkt"):
                chunk_document_words("One sentence.")
            self.assertEqual(chunk_document_words("One sentence.", allow_fallback=True)[1], "regex_fallback_offline")

    def test_probability_at_threshold(self):
        adapter = MiniCheckVerifierAdapter(allow_diagnostic_tokenizer=True)
        adapter._model = object()
        with patch.object(adapter, "_score_chunks", return_value=(0.5, [0.5], 10, False)):
            self.assertFalse(adapter.verify("C", "Claim.", "Evidence.").predicted_support)

    def test_actual_dev_entry_points(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "controlled.json"
            run_controlled_evaluation(DATA_DIR / "controlled_stress_canonical_draft.jsonl", out,
                                      split="dev", verifier_names=["E1"], allow_unverified_dev_only=True,
                                      limit=8, bootstrap_replicates=5)
            traces = jsonl(out.with_name("controlled_traces.jsonl"))
            self.assertEqual(len(traces), 8)
            self.assertTrue(all(t["predicted_support"] is not None for t in traces))
            self.assertTrue(all(t["stv_warning_only"]["checked"] == t["predicted_support"] for t in traces))
            variants = DATA_DIR / "dev_evidence_variants_g0_g3_draft.jsonl"
            ablation = Path(tmp) / "ablation.json"
            with self.assertRaisesRegex(ValueError, "unverified evidence variants"):
                run_evidence_ablation(variants, ablation, verifier_names=["E1"])
            result = run_evidence_ablation(variants, ablation, verifier_names=["E1"], split="dev",
                                           allow_unverified_dev_only=True, limit_claims=2)
            self.assertEqual(len(jsonl(ablation.with_name("ablation_traces.jsonl"))), 8)
            self.assertTrue(all(v["n_variant_gold_scored"] == 0 for v in result["results"]["E1"]["per_variant"].values()))
