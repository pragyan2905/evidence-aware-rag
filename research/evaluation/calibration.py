"""
Calibration metrics and lightweight post-hoc claim-support calibration.

Rules followed:
  - Raw NLI or reranker scores are NEVER treated as calibrated probabilities.
  - Any fitted LogisticRegression calibrator is trained ONLY on the calibration split
    and evaluated strictly on the held-out test split.
  - Calibration metrics (AUROC, AUPRC, Brier score, ECE) are reported separately
    from verification accuracy.
"""

from typing import Dict, List, Sequence
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score

from research.verification.schemas import (
    DeterministicCheckResult,
    EvidenceMapping,
    MappingStatus,
    NLILabel,
    NLIVerificationResult,
)


def compute_ece(y_true: Sequence[int], y_prob: Sequence[float], n_bins: int = 10) -> float:
    """Computes Expected Calibration Error (ECE) over equal-width probability bins."""
    yt = np.asarray(y_true, dtype=float)
    yp = np.asarray(y_prob, dtype=float)
    if len(yt) == 0:
        return 0.0

    bin_edges = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    n = len(yt)

    for i in range(n_bins):
        lo, hi = bin_edges[i], bin_edges[i + 1]
        if i == n_bins - 1:
            mask = (yp >= lo) & (yp <= hi)
        else:
            mask = (yp >= lo) & (yp < hi)
        count = int(np.sum(mask))
        if count == 0:
            continue
        avg_conf = float(np.mean(yp[mask]))
        avg_acc = float(np.mean(yt[mask]))
        ece += (count / n) * abs(avg_acc - avg_conf)

    return round(float(ece), 4)


def compute_calibration_metrics(
    y_true: Sequence[int],
    y_prob: Sequence[float],
    n_bins: int = 10,
) -> Dict[str, object]:
    """
    Computes AUROC, AUPRC, Brier score, and ECE.
    Returns None for AUROC/AUPRC when y_true contains only one class.
    """
    yt = np.asarray(y_true, dtype=int)
    yp = np.clip(np.asarray(y_prob, dtype=float), 0.0, 1.0)
    if len(yt) == 0:
        return {"n": 0, "auroc": None, "auprc": None, "brier_score": None, "ece": None}

    has_both_classes = len(np.unique(yt)) >= 2
    auroc = round(float(roc_auc_score(yt, yp)), 4) if has_both_classes else None
    auprc = round(float(average_precision_score(yt, yp)), 4) if has_both_classes else None
    brier = round(float(brier_score_loss(yt, yp)), 4)
    ece = compute_ece(yt, yp, n_bins=n_bins)

    return {
        "n": int(len(yt)),
        "positive_rate": round(float(np.mean(yt)), 4),
        "auroc": auroc,
        "auprc": auprc,
        "brier_score": brier,
        "ece": ece,
    }


def extract_claim_features(
    mapping: EvidenceMapping,
    nli: NLIVerificationResult,
    det: DeterministicCheckResult,
) -> List[float]:
    """
    Extracts a compact 6-feature vector for one claim:
      [nli_entail, nli_contradict, citation_valid, numeric_grounded, entity_consistent, version_consistent]
    """
    ent = float(nli.scores.get(NLILabel.ENTAILMENT.value, 0.0))
    con = float(nli.scores.get(NLILabel.CONTRADICTION.value, 0.0))
    is_mapped = 1.0 if mapping.mapping_status == MappingStatus.MAPPED else 0.0
    return [
        ent,
        con,
        1.0 if (det.citation_valid and is_mapped > 0.5) else 0.0,
        1.0 if det.numeric_grounded else 0.0,
        1.0 if det.entity_consistent else 0.0,
        1.0 if det.version_consistent else 0.0,
    ]


class ClaimConfidenceCalibrator:
    """
    Lightweight LogisticRegression calibrator trained strictly on the calibration split
    to map verification signals to calibrated support probabilities.
    """

    def __init__(self, c_reg: float = 1.0):
        self.model = LogisticRegression(C=c_reg, max_iter=1000, random_state=42)
        self.is_fitted = False

    def fit(self, X_cal: Sequence[Sequence[float]], y_cal: Sequence[int]) -> "ClaimConfidenceCalibrator":
        X_arr = np.asarray(X_cal, dtype=float)
        y_arr = np.asarray(y_cal, dtype=int)
        if len(np.unique(y_arr)) < 2:
            raise ValueError("Calibration split must contain both supported (1) and unsupported (0) claims.")
        self.model.fit(X_arr, y_arr)
        self.is_fitted = True
        return self

    def predict_proba(self, X_eval: Sequence[Sequence[float]]) -> List[float]:
        if not self.is_fitted:
            raise RuntimeError("ClaimConfidenceCalibrator must be fit on the calibration split before predicting.")
        X_arr = np.asarray(X_eval, dtype=float)
        probs = self.model.predict_proba(X_arr)[:, 1]
        return [round(float(p), 6) for p in probs]
