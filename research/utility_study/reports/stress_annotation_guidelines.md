# Controlled Stress-Test Annotation Guidelines

1. Verify **every** item against its verbatim source passage only; do not rely on unretrieved 3GPP knowledge.
2. Distinguish `entailed` (faithful paraphrase/equivalent unit conversion), `partially_supported` (condition omission or modality weakening/strengthening), `not_stated` (unmentioned entity/parameter/release), and `contradicted` (direct factual/numeric/negation/branch conflict).
3. Check equivalent unit conversions (`9000 bytes = 72000 bits`, `6 s = 6000 ms`) are labeled `entailed`.
4. Record `APPROVED` or `NEEDS_CORRECTION` in `stress_benchmark_review.csv`; leave unreviewed items `PENDING` (`draft_unverified`).
