#!/usr/bin/env python3
"""Repository-level checks: layout, bibliography consistency, provenance, hygiene.

Run from the repository root (``make check`` does this).
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    ".gitignore",
    "Makefile",
    "WORKSPACE_AUDIT.md",
    "docs/00_project_overview.md",
    "docs/01_research_questions.md",
    "docs/02_related_work.md",
    "docs/03_conceptual_framework.md",
    "docs/04_annotation_codebook.md",
    "docs/05_data_protocol.md",
    "docs/06_team_workflow.md",
    "docs/07_validity_and_ethics.md",
    "docs/decision_log.md",
    "docs/team_status.md",
    "literature/README.md",
    "literature/literature_matrix.csv",
    "literature/references.bib",
    "tasks/phase1/README.md",
    "tasks/phase2/README.md",
    "tasks/phase3/README.md",
    "data/raw/pilot/SOURCES.csv",
    "src/data_processing/gitskills_query.py",
    "src/annotation/label_schema.py",
    "src/analysis/prevalence.py",
    "src/analysis/cooccurrence.py",
    "paper/main.tex",
    "paper/references.bib",
    "paper/figures/fig1_framework.pdf",
    "scripts/check_paper.py",
]

MIN_DOC_BYTES = 800
CITE_RE = re.compile(r"\\cite\{([^}]*)\}")
BIB_RE = re.compile(r"@\w+\{([^,]+),")
ABS_PATH_RE = re.compile(r"[A-Za-z]:\\|[A-Za-z]:/[A-Za-z]")

#: Paper sources that may contain citations.
PAPER_SOURCES = ["paper/main.tex", *sorted(f"paper/sections/{p.name}" for p in (ROOT / "paper" / "sections").glob("*.tex"))]


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def emit(self) -> int:
        for warning in self.warnings:
            print(f"WARN  {warning}")
        for error in self.errors:
            print(f"ERROR {error}")
        print(
            f"{'FAIL' if self.errors else 'OK'}: "
            f"{len(self.errors)} error(s), {len(self.warnings)} warning(s)"
        )
        return 1 if self.errors else 0


def check_layout(report: Report) -> None:
    for relative in REQUIRED:
        path = ROOT / relative
        if not path.exists():
            report.error(f"missing required file: {relative}")
        elif path.suffix in {".md"} and path.stat().st_size < MIN_DOC_BYTES:
            report.warn(f"{relative} is only {path.stat().st_size} bytes")


def check_gitignore(report: Report) -> None:
    text = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in ("paper/build/", "*.aux", "data/raw/*.db", "__pycache__/", "*.parquet"):
        if pattern not in text:
            report.error(f".gitignore does not cover {pattern!r}")


def check_bibliography(report: Report) -> None:
    bib_path = ROOT / "paper" / "references.bib"
    bib_text = bib_path.read_text(encoding="utf-8")
    keys = set(BIB_RE.findall(bib_text))
    if not keys:
        report.error("paper/references.bib has no entries")
        return

    cited: set[str] = set()
    for relative in PAPER_SOURCES:
        path = ROOT / relative
        if not path.exists():
            report.error(f"missing paper source: {relative}")
            continue
        for group in CITE_RE.findall(path.read_text(encoding="utf-8")):
            cited.update(key.strip() for key in group.split(",") if key.strip())

    unknown = sorted(cited - keys)
    if unknown:
        report.error(f"cited but not in bibliography: {unknown}")
    uncited = sorted(keys - cited)
    if uncited:
        report.error(f"bibliography entries never cited: {uncited}")

    matrix_path = ROOT / "literature" / "literature_matrix.csv"
    rows = list(csv.DictReader(matrix_path.open(encoding="utf-8")))
    if len(rows) < 7:
        report.error(f"literature matrix has {len(rows)} rows (expected >= 7)")
    matrix_ids = {row["paper_id"] for row in rows}
    if matrix_ids != keys:
        report.error(
            "literature matrix paper_ids and bib keys differ: "
            f"only in matrix {sorted(matrix_ids - keys)}, only in bib {sorted(keys - matrix_ids)}"
        )
    for row in rows:
        status = (row.get("verification_status") or "").strip()
        if not status.startswith("verified"):
            report.error(f"literature entry {row['paper_id']!r} is not verified: {status!r}")

    mirror = ROOT / "literature" / "references.bib"
    if mirror.exists() and mirror.read_text(encoding="utf-8") != bib_text:
        report.warn("literature/references.bib differs from paper/references.bib")


def check_python_paths(report: Report) -> None:
    for path in sorted(ROOT.glob("scripts/*.py")) + sorted(ROOT.glob("src/**/*.py")):
        text = path.read_text(encoding="utf-8")
        for match in ABS_PATH_RE.findall(text):
            report.error(f"{path.relative_to(ROOT)} contains an absolute path: {match!r}")


def strip_comments(text: str) -> str:
    """Drop LaTeX comment lines (so comments cannot trip format checks)."""
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("%"))


def check_paper_shape(report: Report) -> None:
    main_tex = strip_comments((ROOT / "paper" / "main.tex").read_text(encoding="utf-8"))
    if r"\documentclass[10pt,conference]{IEEEtran}" not in main_tex:
        report.error("paper/main.tex must use IEEEtran 10pt conference")
    if "compsoc" in main_tex:
        report.error("paper/main.tex must not use compsoc options")
    if "acmart" in main_tex:
        report.error("paper/main.tex must not use the ACM acmart class")
    for section in (
        "01_introduction",
        "02_related_work",
        "03_research_questions",
        "04_methodology",
        "05_results",
        "06_discussion",
        "07_ethics",
        "08_threats_to_validity",
        "09_conclusion",
    ):
        if f"\\input{{sections/{section}}}" not in main_tex:
            report.error(f"main.tex does not input sections/{section}")


def check_placeholders_in_docs(report: Report) -> None:
    # The codebook must not claim results; results live in paper + results/.
    for relative in ("docs/01_research_questions.md", "docs/04_annotation_codebook.md"):
        text = (ROOT / relative).read_text(encoding="utf-8")
        if "TODO" in text and "INTERNAL-TODO" not in text:
            report.warn(f"{relative} contains bare TODO markers")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args(argv)
    report = Report()
    check_layout(report)
    check_gitignore(report)
    check_bibliography(report)
    check_python_paths(report)
    check_paper_shape(report)
    check_placeholders_in_docs(report)
    return report.emit()


if __name__ == "__main__":
    raise SystemExit(main())
