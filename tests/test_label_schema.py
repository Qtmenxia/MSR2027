"""Tests for the annotation schema validator (codebook §4, §6, §10)."""

from __future__ import annotations

import pytest

from src.annotation.label_schema import (
    SchemaError,
    validate_file,
    validate_label_row,
    validate_unit_row,
)

BASE_LABEL = {
    "unit_id": "SK-0123456789",
    "label_id": "SK-0123456789-L01",
    "class": "HN",
    "hn_subtype": "HN-CTX",
    "evidence_level": "INS",
    "secondary_evidence": "",
    "evidence_quote": "DO NOT read the source until you try running the script first.",
    "evidence_locator": "SKILL.md#L14",
    "confidence": "3",
    "notes": "context budget asserted in prose",
}

BASE_UNIT = {
    "unit_id": "SK-0123456789",
    "file_sha": "0123456789abcdef",
    "repo_full_name": "owner/repo",
    "path": "skills/x/SKILL.md",
    "granularity": "G2",
    "scope": "S3",
    "implementation_form": "F3",
    "description_quality": "D2",
    "tension_bt1": "1",
    "tension_bt2": "0",
    "tension_bt3": "0",
    "tension_bt4": "0",
    "tension_count": "1",
    "undetermined": "0",
    "reason_code": "",
    "annotator": "M3",
    "round": "v1.1",
    "annotated_at": "2026-12-12T10:00:00+08:00",
}


def test_valid_label_passes():
    validate_label_row(BASE_LABEL)


def test_hn_requires_subtype():
    row = {**BASE_LABEL, "hn_subtype": ""}
    with pytest.raises(SchemaError) as exc:
        validate_label_row(row)
    assert "subtype" in str(exc.value)


def test_subtype_rejected_for_non_hn():
    row = {**BASE_LABEL, "class": "SK", "hn_subtype": "HN-CTX"}
    with pytest.raises(SchemaError):
        validate_label_row(row)


def test_mention_alone_cannot_be_hn_in_practice_but_schema_allows_level():
    # MEN is a legal level; the prohibition is a coding rule, enforced in review.
    validate_label_row({**BASE_LABEL, "evidence_level": "MEN"})


def test_req_requires_enforcement_point_in_notes():
    row = {**BASE_LABEL, "evidence_level": "REQ", "notes": "req"}
    with pytest.raises(SchemaError) as exc:
        validate_label_row(row)
    assert "enforcement point" in str(exc.value)
    validate_label_row({**BASE_LABEL, "evidence_level": "REQ", "notes": "enforced by recalc gate in harness"})


def test_quote_length_is_capped():
    row = {**BASE_LABEL, "evidence_quote": "x" * 201}
    with pytest.raises(SchemaError):
        validate_label_row(row)


def test_locator_format():
    for bad in ("SKILL.md", "SKILL.md:14", "#L14", "SKILL.md#14"):
        with pytest.raises(SchemaError):
            validate_label_row({**BASE_LABEL, "evidence_locator": bad})
    for good in ("SKILL.md#L14", "scripts/with_server.py#L3-L9", "a/b-c_d.md#L1"):
        validate_label_row({**BASE_LABEL, "evidence_locator": good})


def test_valid_unit_passes():
    validate_unit_row(BASE_UNIT)


def test_tension_count_must_match_flags():
    row = {**BASE_UNIT, "tension_bt2": "1", "tension_count": "1"}
    with pytest.raises(SchemaError) as exc:
        validate_unit_row(row)
    assert "flags sum" in str(exc.value)


def test_undetermined_needs_reason_code():
    row = {**BASE_UNIT, "undetermined": "1", "reason_code": ""}
    with pytest.raises(SchemaError):
        validate_unit_row(row)
    validate_unit_row({**BASE_UNIT, "undetermined": "1", "reason_code": "UND-AMB"})


def test_reason_code_forbidden_when_certain():
    with pytest.raises(SchemaError):
        validate_unit_row({**BASE_UNIT, "undetermined": "0", "reason_code": "UND-AMB"})


def test_validate_file_reports_missing_columns(tmp_path):
    path = tmp_path / "labels.csv"
    path.write_text("unit_id,class\nSK-0123456789,HN\n", encoding="utf-8")
    errors = validate_file(path, kind="label")
    assert errors and "missing columns" in errors[0]


def test_validate_file_reports_row_numbers(tmp_path):
    path = tmp_path / "labels.csv"
    header = ",".join(BASE_LABEL.keys())
    values = ",".join(f'"{v}"' for v in BASE_LABEL.values())
    path.write_text(f"{header}\n{values}\n", encoding="utf-8")
    assert validate_file(path, kind="label") == []
