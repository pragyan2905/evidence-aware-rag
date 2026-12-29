# Controlled Stress-Test Quality & Shortcut Report (`draft_unverified`)

- **Total canonical items:** `187` across `21` independent dependency clusters.
- **Contrastive supported–mutated pairs:** `89`.
- **Superficial paraphrases (excluded from meaningful robustness subset):** `19`.
- **Canonical-to-export discrepancies:** `0` (verified programmatically).
- **Automated quality flags raised:** `0`.

## Strict Fidelity vs. Logical Entailment Label Counts
- `strict_technical_fidelity_label`: `{'entailed': 98, 'contradicted': 25, 'not_stated': 25, 'partially_supported': 39}`
- `ordinary_logical_entailment_label`: `{'entailed': 98, 'contradicted': 25, 'not_stated': 25, 'entailed_normative_weakening': 16, 'partially_supported': 19, 'entailed_narrower_case': 4}`

## Lexical & Length Shortcut Diagnostics
- Positive (`entailed`) mean Jaccard vs evidence: **`0.3119`** | mean char length: **`211.7`**
- Negative (non-entailed) mean Jaccard vs evidence: **`0.3337`** | mean char length: **`238.5`**
