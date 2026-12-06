#!/usr/bin/env python3
"""Paper-level checks: citations, page budget, fonts, anonymity, placeholders.

Run from the repository root (``make check`` does this):

    python scripts/check_paper.py           # warnings for placeholders
    python scripts/check_paper.py --strict  # fail if any TBD remains

Exit code 0 only if every hard check passes.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
BUILD = PAPER / "build"
PDF = BUILD / "main.pdf"
LOG = BUILD / "main.log"
AUX = BUILD / "main.aux"

BODY_PAGE_LIMIT = 4
TOTAL_PAGE_LIMIT = 5

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
TITLE_PREFIX = "Where Do Agent Capabilities Belong"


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


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def strip_comments(text: str) -> str:
    """Drop LaTeX comment lines so comments cannot trip the format checks."""
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("%"))


def aux_label_page(aux: str, label: str) -> int | None:
    match = re.search(r"\\newlabel\{" + re.escape(label) + r"\}\{\{[^}]*\}\{(\d+)\}", aux)
    return int(match.group(1)) if match else None


def count_placeholders() -> tuple[int, list[str]]:
    total = 0
    per_file: list[str] = []
    targets = [PAPER / "main.tex", *sorted((PAPER / "sections").glob("*.tex")),
               *sorted((PAPER / "tables").glob("*.tex"))]
    for path in targets:
        hits = len(re.findall(r"\\tbd\b", read_text(path)))
        if hits:
            total += hits
            per_file.append(f"{path.relative_to(ROOT)}: {hits}")
    return total, per_file


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="fail when placeholders remain")
    args = parser.parse_args(argv)

    report = Report()
    if not PDF.exists():
        print(f"ERROR missing {PDF.relative_to(ROOT)}; run `make paper` first")
        return 1

    import fitz  # PyMuPDF
    from pypdf import PdfReader

    reader = PdfReader(str(PDF))
    pages = len(reader.pages)
    report.warnings.append(f"PDF has {pages} page(s)")

    aux = read_text(AUX) if AUX.exists() else ""
    body_end = aux_label_page(aux, "endofbody")
    if body_end is None:
        report.error("cannot read \\label{endofbody} page from main.aux")
    else:
        if body_end > BODY_PAGE_LIMIT:
            report.error(f"body ends on page {body_end} (limit {BODY_PAGE_LIMIT})")
        else:
            report.warnings.append(f"body ends on page {body_end}")

    if pages > TOTAL_PAGE_LIMIT:
        report.error(f"PDF has {pages} pages (limit {TOTAL_PAGE_LIMIT}: 4 body + 1 references)")

    log = read_text(LOG) if LOG.exists() else ""
    for pattern, message in (
        (r"Citation `([^']+)' .*undefined", "undefined citation"),
        (r"Reference `([^']+)' .*undefined", "undefined reference"),
        (r"There were undefined references", "undefined references present"),
        (r"Label\(s\) may have changed", "labels changed; rerun latexmk"),
    ):
        hits = re.findall(pattern, log)
        if hits:
            report.error(f"{message}: {hits if isinstance(hits[0], str) else len(hits)}")

    doc = fitz.open(str(PDF))
    first_text = doc[0].get_text()
    if TITLE_PREFIX not in first_text.replace("\n", " "):
        report.error("title not found on page 1")

    body_pages = min(body_end or pages, pages)
    body_text = "\n".join(doc[i].get_text() for i in range(body_pages))
    if "[?]" in body_text:
        report.error("found '[?]' in the body: an unresolved citation is rendered")

    for match in sorted(set(EMAIL_RE.findall(body_text))):
        report.error(f"possible email address in body: {match}")
    for forbidden in ("Acknowledg", "acknowledg"):
        if forbidden in body_text:
            report.warn(f"found '{forbidden}' in the body; check anonymity")

    metadata = doc.metadata or {}
    author = (metadata.get("author") or "").strip()
    if author and author.lower() not in {"", "anonymous", "anonymous submission"}:
        report.error(f"PDF metadata author is not anonymous: {author!r}")

    fonts = doc[0].get_fonts()
    missing = [f[3] for f in fonts if not f[1] or f[1] == "n/a"]
    if missing:
        report.error(f"fonts not embedded on page 1: {missing}")
    else:
        report.warnings.append(f"{len(fonts)} embedded font(s) on page 1")

    total_tbd, per_file = count_placeholders()
    if total_tbd:
        message = f"{total_tbd} placeholder(s) remain: " + "; ".join(per_file)
        if args.strict:
            report.error(message)
        else:
            report.warn(message)
    else:
        report.warnings.append("no \\tbd placeholders left")

    main_tex = strip_comments(read_text(PAPER / "main.tex"))
    if r"\documentclass[10pt,conference]{IEEEtran}" not in main_tex:
        report.error("main.tex is not IEEEtran 10pt conference")
    if "compsoc" in main_tex:
        report.error("main.tex uses a compsoc option (forbidden by the CFP)")

    return report.emit()


if __name__ == "__main__":
    raise SystemExit(main())
