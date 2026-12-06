#!/usr/bin/env python3
"""Compile the paper without latexmk (pdflatex + bibtex + 2x pdflatex).

``make paper-manual`` runs this from inside ``paper/``. It exists for machines
where latexmk is unavailable; on this machine latexmk works and is preferred.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str], cwd: Path, env: dict[str, str] | None = None) -> None:
    print("+", " ".join(command))
    result = subprocess.run(command, cwd=cwd, env=env)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> int:
    paper = ROOT / "paper"
    build = paper / "build"
    build.mkdir(exist_ok=True)

    if shutil.which("pdflatex") is None:
        print("error: pdflatex not on PATH", file=sys.stderr)
        return 2

    env = dict(os.environ)
    env["BIBINPUTS"] = str(paper)

    run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
         "-output-directory=build", "main.tex"], cwd=paper, env=env)
    run(["bibtex", "build/main"], cwd=paper, env=env)
    for _ in range(2):
        run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             "-output-directory=build", "main.tex"], cwd=paper, env=env)

    pdf = build / "main.pdf"
    print(f"built {pdf.relative_to(ROOT)} ({pdf.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
