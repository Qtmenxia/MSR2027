#!/usr/bin/env python3
"""Remove LaTeX build products and Python caches (``make clean``)."""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def remove(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path)
        print(f"removed {path.relative_to(ROOT)}/")
    elif path.exists():
        path.unlink()
        print(f"removed {path.relative_to(ROOT)}")


def main() -> int:
    build = ROOT / "paper" / "build"
    if build.exists():
        for child in build.iterdir():
            remove(child)
    else:
        print("nothing to clean in paper/build")

    for pattern in ("__pycache__", ".pytest_cache"):
        for path in ROOT.rglob(pattern):
            if ".git" not in path.parts:
                remove(path)

    remove(ROOT / "paper" / "main.pdf")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
