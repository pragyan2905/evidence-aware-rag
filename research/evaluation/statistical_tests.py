"""
Statistical significance tests for paired evaluation comparisons (e.g., E0 vs E3).
Implements:
  - Paired bootstrap confidence intervals for metric differences.
  - Exact two-sided McNemar test for paired binary outcomes.
"""

import math
import random
from typing import Dict, Sequence


def paired_bootstrap_ci(
    values_a: Sequence[float],
    values_b: Sequence[float],
    n_boot: int = 2000,
    alpha: float = 0.05,
    seed: int = 42,
) -> Dict[str, object]:
    """
    Computes a paired bootstrap confidence interval for `mean(values_b) - mean(values_a)`.
    """
    if len(values_a) != len(values_b):
        raise ValueError("Paired bootstrap requires equal-length sequences.")
    n = len(values_a)
    if n == 0:
        raise ValueError("Cannot run bootstrap on empty sequences.")

    rng = random.Random(seed)
    mean_a = sum(values_a) / n
    mean_b = sum(values_b) / n
    observed_diff = mean_b - mean_a

    diffs = []
    for _ in range(n_boot):
        indices = [rng.randrange(n) for _ in range(n)]
        boot_a = sum(values_a[i] for i in indices) / n
        boot_b = sum(values_b[i] for i in indices) / n
        diffs.append(boot_b - boot_a)

    diffs.sort()
    lo_idx = max(0, int((alpha / 2.0) * n_boot))
    hi_idx = min(n_boot - 1, int((1.0 - alpha / 2.0) * n_boot))
    ci_low = diffs[lo_idx]
    ci_high = diffs[hi_idx]

    return {
        "n": n,
        "mean_a": round(mean_a, 4),
        "mean_b": round(mean_b, 4),
        "diff_b_minus_a": round(observed_diff, 4),
        "ci_low": round(ci_low, 4),
        "ci_high": round(ci_high, 4),
        "alpha": alpha,
        "significant": bool(ci_low > 0.0 or ci_high < 0.0),
    }


def mcnemar_test(outcomes_a: Sequence[bool], outcomes_b: Sequence[bool]) -> Dict[str, object]:
    """
    Exact two-sided McNemar test on paired binary outcomes (True=correct, False=error).
    Counts discordant pairs:
      n10: A=True,  B=False
      n01: A=False, B=True
    """
    if len(outcomes_a) != len(outcomes_b):
        raise ValueError("McNemar test requires equal-length sequences.")

    n10 = sum(1 for a, b in zip(outcomes_a, outcomes_b) if a and not b)
    n01 = sum(1 for a, b in zip(outcomes_a, outcomes_b) if not a and b)
    discordant = n10 + n01

    if discordant == 0:
        p_value = 1.0
    else:
        k = min(n10, n01)
        # Exact two-sided binomial p-value under H0: p = 0.5
        tail_prob = sum(math.comb(discordant, i) * (0.5 ** discordant) for i in range(0, k + 1))
        p_value = min(1.0, 2.0 * tail_prob)

    return {
        "n": len(outcomes_a),
        "a_only_correct_n10": n10,
        "b_only_correct_n01": n01,
        "discordant_pairs": discordant,
        "p_value": round(p_value, 6),
        "significant_p05": p_value < 0.05,
    }
