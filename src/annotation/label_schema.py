"""Label schema validation for the annotation tables.

Machine-readable mirror of ``docs/04_annotation_codebook.md`` §10. The
validator is deliberately strict: a malformed annotation must not reach
``results/``.

Two tables are validated:

``labels_long_<annotator>.csv`` (label level)
    unit_id, label_id, class, hn_subtype, evidence_level, secondary_evidence,
    evidence_quote, evidence_locator, confidence, notes

``unit_meta_<annotator>.csv`` (unit level)
    unit_id, file_sha, repo_full_name, path, granularity, scope,
    implementation_form, description_quality, tension_bt1..bt4,
    tension_count, undetermined, reason_code, annotator, round, annotated_at

CLI::

    python -m src.annotation.label_schema labels.csv --kind label
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Iterable, Mapping, Sequence

CLASSES: tuple[str, ...] = ("HN", "SK", "TL", "PC")
HN_SUBTYPES: tuple[str, ...] = (
    "HN-CTX",
    "HN-EXEC",
    "HN-ORCH",
    "HN-TOOL",
    "HN-STATE",
    "HN-EVID",
)
EVIDENCE_LEVELS: tuple[str, ...] = ("MEN", "INS", "MEC", "REQ")
GRANULARITY: tuple[str, ...] = ("G1", "G2", "G3", "G4")
SCOPES: tuple[str, ...] = ("S1", "S2", "S3", "S4")
FORMS: tuple[str, ...] = ("F1", "F2", "F3", "F4", "F5")
DESCRIPTION_LEVELS: tuple[str, ...] = ("D0", "D1", "D2", "D3")
REASON_CODES: tuple[str, ...] = (
    "UND-AMB",
    "UND-TRUNC",
    "UND-MISSING",
    "UND-CONFLICT",
    "UND-NOINFO",
)

LABEL_COLUMNS: tuple[str, ...] = (
    "unit_id",
    "label_id",
    "class",
    "hn_subtype",
    "evidence_level",
    "secondary_evidence",
    "evidence_quote",
    "evidence_locator",
    "confidence",
    "notes",
)

UNIT_COLUMNS: tuple[str, ...] = (
    "unit_id",
    "file_sha",
    "repo_full_name",
    "path",
    "granularity",
    "scope",
    "implementation_form",
    "description_quality",
    "tension_bt1",
    "tension_bt2",
    "tension_bt3",
    "tension_bt4",
    "tension_count",
    "undetermined",
    "reason_code",
    "annotator",
    "round",
    "annotated_at",
)

_TENSION_COLUMNS: tuple[str, ...] = (
    "tension_bt1",
    "tension_bt2",
    "tension_bt3",
    "tension_bt4",
)

_UNIT_ID_RE = re.compile(r"^SK-[0-9a-f]{10}$")
_LOCATOR_RE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_./-]*#L\d+(-L\d+)?$")
MAX_QUOTE_CHARS = 200


class SchemaError(ValueError):
    """Raised with one message containing every problem found in a row."""

    def __init__(self, problems: Sequence[str]) -> None:
        self.problems = list(problems)
        super().__init__("; ".join(self.problems))


def _get(row: Mapping[str, object], key: str) -> str:
    value = row.get(key, "")
    return "" if value is None else str(value).strip()


def _enum(problems: list[str], row: Mapping[str, object], column: str, allowed: Iterable[str]) -> None:
    value = _get(row, column)
    if value not in tuple(allowed):
        problems.append(f"{column}={value!r} not in {tuple(allowed)}")


def validate_label_row(row: Mapping[str, object]) -> None:
    """Validate one label-level annotation record."""
    problems: list[str] = []

    unit_id = _get(row, "unit_id")
    if not _UNIT_ID_RE.match(unit_id):
        problems.append(f"unit_id={unit_id!r} must match SK-<10 hex>")

    label_id = _get(row, "label_id")
    if not label_id:
        problems.append("label_id is required")

    _enum(problems, row, "class", CLASSES)
    _enum(problems, row, "evidence_level", EVIDENCE_LEVELS)

    secondary = _get(row, "secondary_evidence")
    if secondary and secondary not in EVIDENCE_LEVELS:
        problems.append(f"secondary_evidence={secondary!r} not in {EVIDENCE_LEVELS}")
    if secondary and secondary == _get(row, "evidence_level"):
        problems.append("secondary_evidence must differ from evidence_level")

    subtype = _get(row, "hn_subtype")
    if _get(row, "class") == "HN":
        if subtype not in HN_SUBTYPES:
            problems.append(f"HN label needs a subtype from {HN_SUBTYPES}, got {subtype!r}")
    elif subtype:
        problems.append(f"hn_subtype={subtype!r} is only allowed when class=HN")

    quote = _get(row, "evidence_quote")
    if not quote:
        problems.append("evidence_quote is required (verbatim, <=200 chars)")
    elif len(quote) > MAX_QUOTE_CHARS:
        problems.append(f"evidence_quote is {len(quote)} chars (max {MAX_QUOTE_CHARS})")

    locator = _get(row, "evidence_locator")
    if not _LOCATOR_RE.match(locator):
        problems.append(f"evidence_locator={locator!r} must look like 'SKILL.md#L12-L14'")

    confidence = _get(row, "confidence")
    if confidence not in {"1", "2", "3"}:
        problems.append(f"confidence={confidence!r} must be 1, 2 or 3")

    if _get(row, "evidence_level") == "REQ":
        notes = _get(row, "notes")
        if len(notes) < 10:
            problems.append(
                "REQ requires notes naming the enforcement point "
                "(who guarantees the invariant); see codebook §4"
            )

    if problems:
        raise SchemaError(problems)


def validate_unit_row(row: Mapping[str, object]) -> None:
    """Validate one unit-level annotation record."""
    problems: list[str] = []

    unit_id = _get(row, "unit_id")
    if not _UNIT_ID_RE.match(unit_id):
        problems.append(f"unit_id={unit_id!r} must match SK-<10 hex>")

    for column in ("file_sha", "repo_full_name", "path", "annotator", "round", "annotated_at"):
        if not _get(row, column):
            problems.append(f"{column} is required")

    _enum(problems, row, "granularity", GRANULARITY)
    _enum(problems, row, "scope", SCOPES)
    _enum(problems, row, "implementation_form", FORMS)
    _enum(problems, row, "description_quality", DESCRIPTION_LEVELS)

    flags: list[int] = []
    for column in _TENSION_COLUMNS:
        value = _get(row, column)
        if value not in {"0", "1"}:
            problems.append(f"{column}={value!r} must be 0 or 1")
        else:
            flags.append(int(value))

    tension_count = _get(row, "tension_count")
    if tension_count not in {"0", "1", "2", "3", "4"}:
        problems.append(f"tension_count={tension_count!r} must be 0..4")
    elif flags and int(tension_count) != sum(flags):
        problems.append(
            f"tension_count={tension_count} but flags sum to {sum(flags)}"
        )

    undetermined = _get(row, "undetermined")
    reason = _get(row, "reason_code")
    if undetermined not in {"0", "1"}:
        problems.append(f"undetermined={undetermined!r} must be 0 or 1")
    elif undetermined == "1" and reason not in REASON_CODES:
        problems.append(f"undetermined=1 needs reason_code from {REASON_CODES}, got {reason!r}")
    elif undetermined == "0" and reason:
        problems.append("reason_code must be empty when undetermined=0")

    if problems:
        raise SchemaError(problems)


def validate_file(path: str | Path, kind: str = "label") -> list[str]:
    """Validate a whole CSV file; return a list of ``row N: ...`` errors."""
    path = Path(path)
    required = LABEL_COLUMNS if kind == "label" else UNIT_COLUMNS
    validator = validate_label_row if kind == "label" else validate_unit_row
    errors: list[str] = []

    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in required if c not in (reader.fieldnames or [])]
        if missing:
            return [f"{path.name}: missing columns {missing}"]
        for number, row in enumerate(reader, start=2):
            try:
                validator(row)
            except SchemaError as exc:
                errors.extend(f"{path.name}: row {number}: {p}" for p in exc.problems)
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate annotation CSV files.")
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--kind", choices=("label", "unit"), default="label")
    args = parser.parse_args(argv)

    all_errors: list[str] = []
    for path in args.paths:
        all_errors.extend(validate_file(path, kind=args.kind))

    for error in all_errors:
        print(error, file=sys.stderr)
    print(f"{'FAIL' if all_errors else 'OK'}: {len(all_errors)} problem(s)")
    return 1 if all_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
