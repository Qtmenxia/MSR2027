"""Class co-occurrence with an exact Fisher test (owner: member 5).

Used for RQ1 mixed-responsibility reporting and for the RQ2 intersection
matrices. The test is computed from the hypergeometric distribution, so no
SciPy dependency is required.
"""

from __future__ import annotations

import math
from typing import Sequence

import pandas as pd

from src.annotation.label_schema import CLASSES
from src.analysis.prevalence import presence_matrix


def fisher_exact(a: int, b: int, c: int, d: int) -> tuple[float, float]:
    """Two-sided Fisher exact test for the 2x2 table ``[[a, b], [c, d]]``.

    Returns ``(p_value, odds_ratio)``. The odds ratio is ``inf`` when a zero
    cell makes it undefined.
    """
    if min(a, b, c, d) < 0:
        raise ValueError("cell counts must be non-negative")

    row1 = a + b
    row2 = c + d
    col1 = a + c
    total = row1 + row2
    if total == 0:
        raise ValueError("empty table")

    def pmf(x: int) -> float:
        return (
            math.comb(col1, x)
            * math.comb(total - col1, row1 - x)
            / math.comb(total, row1)
        )

    lo = max(0, row1 + col1 - total)
    hi = min(row1, col1)
    observed = pmf(a)
    p_value = sum(pmf(x) for x in range(lo, hi + 1) if pmf(x) <= observed * (1 + 1e-9))

    if b * c == 0:
        odds_ratio = float("inf") if a * d > 0 else float("nan")
    else:
        odds_ratio = (a * d) / (b * c)
    return min(1.0, p_value), odds_ratio


def cooccurrence_counts(
    labels: pd.DataFrame,
    unit_ids: Sequence[str] | None = None,
    classes: Sequence[str] = CLASSES,
) -> pd.DataFrame:
    """Pairwise co-occurrence with observed/expected ratio and Fisher p."""
    matrix = presence_matrix(labels, unit_ids, classes)
    n = len(matrix)
    rows = []
    for i, first in enumerate(classes):
        for second in classes[i + 1:]:
            a = int(((matrix[first] == 1) & (matrix[second] == 1)).sum())
            b = int(((matrix[first] == 1) & (matrix[second] == 0)).sum())
            c = int(((matrix[first] == 0) & (matrix[second] == 1)).sum())
            d = int(((matrix[first] == 0) & (matrix[second] == 0)).sum())
            row_first = a + b
            row_second = a + c
            expected = (row_first * row_second / n) if n else float("nan")
            p_value, odds_ratio = fisher_exact(a, b, c, d) if n else (float("nan"), float("nan"))
            rows.append(
                {
                    "class_a": first,
                    "class_b": second,
                    "n_both": a,
                    "n_a": row_first,
                    "n_b": row_second,
                    "n": n,
                    "expected": expected,
                    "ratio": (a / expected) if expected else float("nan"),
                    "odds_ratio": odds_ratio,
                    "p_value": p_value,
                }
            )
    return pd.DataFrame(rows)


def mixed_skill_rates(
    labels: pd.DataFrame,
    unit_ids: Sequence[str] | None = None,
    classes: Sequence[str] = CLASSES,
) -> dict[str, float]:
    """Share of skills carrying at least two and at least three classes."""
    matrix = presence_matrix(labels, unit_ids, classes)
    counts = matrix.sum(axis=1)
    n = len(matrix)
    if n == 0:
        return {"n": 0, "at_least_two": float("nan"), "at_least_three": float("nan")}
    return {
        "n": n,
        "at_least_two": float((counts >= 2).sum() / n),
        "at_least_three": float((counts >= 3).sum() / n),
    }
