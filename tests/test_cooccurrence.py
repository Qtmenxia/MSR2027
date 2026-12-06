"""Tests for prevalence and co-occurrence estimators."""

from __future__ import annotations

import math

import pandas as pd
import pytest

from src.analysis.cooccurrence import (
    cooccurrence_counts,
    fisher_exact,
    mixed_skill_rates,
)
from src.analysis.prevalence import (
    assertion_without_mechanism,
    class_prevalence,
    evidence_mix,
    hn_share,
    presence_matrix,
    wilson_ci,
)


@pytest.fixture()
def labels() -> pd.DataFrame:
    # Four units: u1 = HN+SK, u2 = HN, u3 = SK+TL, u4 = PC only.
    records = [
        ("u1", "HN", "HN-CTX", "INS"),
        ("u1", "SK", "", "INS"),
        ("u2", "HN", "HN-EVID", "REQ"),
        ("u3", "SK", "", "MEC"),
        ("u3", "TL", "", "MEC"),
        ("u4", "PC", "", "INS"),
    ]
    return pd.DataFrame(records, columns=["unit_id", "class", "hn_subtype", "evidence_level"])


def test_wilson_matches_known_values():
    low, high = wilson_ci(5, 10)
    assert low == pytest.approx(0.2366, abs=1e-3)
    assert high == pytest.approx(0.7634, abs=1e-3)
    assert wilson_ci(0, 10)[0] == 0.0


def test_presence_matrix(labels):
    matrix = presence_matrix(labels, ["u1", "u2", "u3", "u4"])
    assert matrix.loc["u1", "HN"] == 1
    assert matrix.loc["u1", "SK"] == 1
    assert matrix.loc["u2", "SK"] == 0
    assert matrix.loc["u4", "PC"] == 1


def test_class_prevalence(labels):
    table = class_prevalence(labels, ["u1", "u2", "u3", "u4"]).set_index("class")
    assert table.loc["HN", "skills"] == 2
    assert table.loc["SK", "skills"] == 2
    assert table.loc["TL", "skills"] == 1
    assert table.loc["PC", "skills"] == 1
    assert table.loc["HN", "label_share"] == pytest.approx(2 / 6)
    assert table.loc["HN", "prevalence"] == pytest.approx(0.5)


def test_evidence_mix_sums_to_labels(labels):
    table = evidence_mix(labels, ["u1", "u2", "u3", "u4"])
    assert int(table.values.sum()) == len(labels)
    assert table.loc["HN", "REQ"] == 1


def test_hn_share(labels):
    assert hn_share(labels, ["u1", "u2", "u3", "u4"]) == pytest.approx(2 / 6)


def test_assertion_without_mechanism(labels):
    # u1's HN label is INS with no MEC in the same unit -> 1 of 2 HN labels.
    assert assertion_without_mechanism(labels, ["u1", "u2", "u3", "u4"]) == pytest.approx(0.5)


def test_mixed_skill_rates(labels):
    rates = mixed_skill_rates(labels, ["u1", "u2", "u3", "u4"])
    assert rates["n"] == 4
    assert rates["at_least_two"] == pytest.approx(0.5)
    assert rates["at_least_three"] == 0.0


def test_cooccurrence_pairs(labels):
    table = cooccurrence_counts(labels, ["u1", "u2", "u3", "u4"])
    assert len(table) == 6
    row = table[(table.class_a == "HN") & (table.class_b == "SK")].iloc[0]
    assert row["n_both"] == 1
    assert 0.0 <= row["p_value"] <= 1.0


def test_fisher_extremes():
    assert fisher_exact(10, 0, 0, 10)[0] < 1e-4
    p_value, _ = fisher_exact(5, 5, 5, 5)
    assert p_value == pytest.approx(1.0, abs=1e-9)
    assert math.isinf(fisher_exact(10, 0, 0, 10)[1])


def test_fisher_rejects_negative_cells():
    with pytest.raises(ValueError):
        fisher_exact(-1, 0, 0, 1)
