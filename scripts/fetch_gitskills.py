#!/usr/bin/env python3
"""Fetch or verify the GitSkills release file (Tier-F) over HTTPS.

This machine cannot ``git clone`` and is rate-limited on the GitHub REST API
(see ``WORKSPACE_AUDIT.md`` §4.1), so acquisition is a plain HTTPS download with
an md5 check.

Usage::

    python scripts/fetch_gitskills.py --instructions      # print the manual steps
    python scripts/fetch_gitskills.py --check             # verify an existing db
    python scripts/fetch_gitskills.py --full              # download 44.4 GB (needs disk)

The default Tier-S workflow (official 277 MB sample) is a manual browser
download, because the sample ships as a zip inside a GitHub repository that
cannot be cloned here; its URL is printed by ``--instructions``.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TARGET = ROOT / "data" / "raw" / "gitskills" / "agent_skills_release.db"
ZENODO_URL = "https://zenodo.org/records/21875637/files/agent_skills_release.db?download=1"
EXPECTED_MD5 = "b058631fb1926efac6e82a4706646742"
SAMPLE_REPO = "https://github.com/giuseppedestefanis/gitskills-sample"


def md5_of(path: Path, chunk: int = 1 << 20) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        while block := handle.read(chunk):
            digest.update(block)
    return digest.hexdigest()


def print_instructions() -> int:
    print("GitSkills acquisition (docs/05_data_protocol.md §8)\n")
    print("Tier-S (default, 277 MB, 13,000 distinct contents):")
    print(f"  1. open {SAMPLE_REPO}")
    print("  2. download agent_skills_sample.zip")
    print(f"  3. unzip to {DEFAULT_TARGET.parent / 'agent_skills_sample.db'}")
    print("  4. python src/data_processing/build_analysis_units.py \\")
    print("       --db data/raw/gitskills/agent_skills_sample.db \\")
    print("       --out data/processed/analysis_units.csv --sample-size 400 --seed 20261206\n")
    print("Tier-F (optional, 44.4 GB):  python scripts/fetch_gitskills.py --full")
    return 0


def check(path: Path) -> int:
    if not path.exists():
        print(f"missing: {path}", file=sys.stderr)
        return 2
    digest = md5_of(path)
    size_gb = path.stat().st_size / (1024 ** 3)
    print(f"{path}: {size_gb:.1f} GB, md5={digest}")
    if digest != EXPECTED_MD5:
        print(f"md5 mismatch: expected {EXPECTED_MD5}", file=sys.stderr)
        return 1
    print("md5 ok")
    return 0


def download(target: Path) -> int:
    target.parent.mkdir(parents=True, exist_ok=True)
    print(f"downloading ~44.4 GB to {target}; this takes a long time")
    with urllib.request.urlopen(ZENODO_URL) as response, target.open("wb") as handle:
        total = int(response.headers.get("Content-Length") or 0)
        done = 0
        while block := response.read(1 << 20):
            handle.write(block)
            done += len(block)
            if total:
                print(f"\r{done / total:6.1%}", end="", flush=True)
    print()
    return check(target)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instructions", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--target", type=Path, default=DEFAULT_TARGET)
    args = parser.parse_args(argv)

    if args.instructions:
        return print_instructions()
    if args.check:
        return check(args.target)
    if args.full:
        return download(args.target)
    return print_instructions()


if __name__ == "__main__":
    raise SystemExit(main())
