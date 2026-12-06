"""Prevalence and evidence-mix estimators (owner: member 5).

All inputs are the long-format label table described in the codebook:
columns ``unit_id``, ``class``, ``hn_subtype``, ``evidence_level``.
"""

from __future__ import annotations

import math
from typing import Iterable, Sequence

import pandas as pd

from src.annotation.label_schema import CLASSES, EVIDENCE_LEVELS

Z_95 = 1.959963984540054


def wilson_ci(successes: int, n: int, z: float = Z_95) -> tuple[float, float]:
    """Wilson score interval for a binomial proportion (no continuity fix)."""
    if n <= 0:
        raise ValueError("n must be positive")
    p = successes / n
    denominator = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / denominator
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denominator
    return max(0.0, centre - margin), min(1.0, centre + margin)


def _units(labels: pd.DataFrame, unit_ids: Iterable[str] | None) -> list[str]:
    if unit_ids is None:
        return sorted(labels["unit_id"].unique().tolist())
    return list(unit_ids)


def presence_matrix(
    labels: pd.DataFrame,
    unit_ids: Sequence[str] | None = None,
    classes: Sequence[str] = CLASSES,
) -> pd.DataFrame:
    """Binary unit x class matrix (one row per analysed skill)."""
    ids = _units(labels, unit_ids)
    frame = pd.DataFrame(0, index=pd.Index(ids, name="unit_id"), columns=list(classes))
    subset = labels[labels["unit_id"].isin(ids)]
    for unit, klass in zip(subset["unit_id"], subset["class"]):
        if klass in frame.columns:
            frame.loc[unit, klass] = 1
    return frame


def class_prevalence(
    labels: pd.DataFrame,
    unit_ids: Sequence[str] | None = None,
    classes: Sequence[str] = CLASSES,
) -> pd.DataFrame:
    """Skill-level prevalence per class, with Wilson CI and label share."""
    ids = _units(labels, unit_ids)
    n = len(ids)
    matrix = presence_matrix(labels, ids, classes)
    total_labels = int(len(labels[labels["unit_id"].isin(ids)]))
    rows = []
    for klass in classes:
        present = int(matrix[klass].sum())
        low, high = wilson_ci(present, n)
        label_count = int(((labels["unit_id"].isin(ids)) & (labels["class"] == klass)).sum())
        rows.append(
            {
                "class": klass,
                "skills": present,
                "n": n,
                "prevalence": present / n if n else float("nan"),
                "ci_low": low,
                "ci_high": high,
                "labels": label_count,
                "label_share": label_count / total_labels if total_labels else float("nan"),
            }
        )
    return pd.DataFrame(rows)


def evidence_mix(
    labels: pd.DataFrame,
    unit_ids: Sequence[str] | None = None,
    classes: Sequence[str] = CLASSES,
) -> pd.DataFrame:
    """Counts of evidence levels per class (rows sum to each class' labels)."""
    ids = _units(labels, unit_ids)
    subset = labels[labels["unit_id"].isin(ids)]
    table = pd.crosstab(subset["class"], subset["evidence_level"])
    return table.reindex(index=list(classes), columns=list(EVIDENCE_LEVELS), fill_value=0)


def hn_share(labels: pd.DataFrame, unit_ids: Sequence[str] | None = None) -> float:
    """Share of all labels that are harness-native (docs/01, HN share)."""
    ids = _units(labels, unit_ids)
    subset = labels[labels["unit_id"].isin(ids)]
    if subset.empty:
        return float("nan")
    return float((subset["class"] == "HN").sum() / len(subset))


def assertion_without_mechanism(
    labels: pd.DataFrame,
    unit_ids: Sequence[str] | None = None,
) -> float:
    """Share of HN labels at INS level with no MEC label in the same skill.

    This is the quantitative form of tension indicator BT1
    (docs/03_conceptual_framework.md §5).
    """
    ids = _units(labels, unit_ids)
    subset = labels[labels["unit_id"].isin(ids)]
    hn = subset[subset["class"] == "HN"]
    if hn.empty:
        return float("nan")
    has_mechanism = set(hn.loc[hn["evidence_level"] == "MEC", "unit_id"])
    asserted = hn[hn["evidence_level"] == "INS"]
    if asserted.empty:
        return 0.0
    without = asserted[~asserted["unit_id"].isin(has_mechanism)]
    return float(len(without) / len(hn))
