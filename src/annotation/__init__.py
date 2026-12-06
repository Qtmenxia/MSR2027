"""Annotation schema, enums and validation (owner: member 3).

The enums here are the machine-readable mirror of
``docs/04_annotation_codebook.md``. If the codebook changes, this module
changes in the same commit and the codebook version is bumped.
"""

from src.annotation.label_schema import (
    CLASSES,
    DESCRIPTION_LEVELS,
    EVIDENCE_LEVELS,
    FORMS,
    GRANULARITY,
    HN_SUBTYPES,
    LABEL_COLUMNS,
    REASON_CODES,
    SCOPES,
    UNIT_COLUMNS,
    SchemaError,
    validate_label_row,
    validate_unit_row,
)

__all__ = [
    "CLASSES",
    "DESCRIPTION_LEVELS",
    "EVIDENCE_LEVELS",
    "FORMS",
    "GRANULARITY",
    "HN_SUBTYPES",
    "LABEL_COLUMNS",
    "REASON_CODES",
    "SCOPES",
    "UNIT_COLUMNS",
    "SchemaError",
    "validate_label_row",
    "validate_unit_row",
]
