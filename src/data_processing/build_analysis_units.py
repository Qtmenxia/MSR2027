"""Build ``data/processed/analysis_units.csv`` from a GitSkills database.

Usage::

    python src/data_processing/build_analysis_units.py \
        --db data/raw/gitskills/agent_skills_sample.db \
        --out data/processed/analysis_units.csv \
        --sample-size 400 --seed 20261206

Exit codes: 0 success, 2 unusable input (missing DB / empty frame).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

from src.data_processing.gitskills_query import (
    DATA_VERSION,
    MIN_BODY_CHARS,
    EmptyAnalysisFrame,
    exclusion_funnel,
    load_analysis_units,
    stratified_sample,
    table_sha256,
)

ROOT = Path(__file__).resolve().parents[2]


def _script_sha() -> str:
    blob = Path(__file__).read_bytes()
    return hashlib.sha256(blob).hexdigest()[:16]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", required=True, help="path to the GitSkills SQLite file")
    parser.add_argument("--out", default=str(ROOT / "data" / "processed" / "analysis_units.csv"))
    parser.add_argument("--exclusions", default=str(ROOT / "data" / "interim" / "exclusions.csv"))
    parser.add_argument("--min-body", type=int, default=MIN_BODY_CHARS)
    parser.add_argument("--sample-size", type=int, default=400)
    parser.add_argument("--seed", type=int, default=20261206)
    parser.add_argument("--pilot-size", type=int, default=40)
    parser.add_argument("--no-sample", action="store_true", help="emit every frame row")
    args = parser.parse_args(argv)

    try:
        frame = load_analysis_units(args.db, min_body=args.min_body)
    except (FileNotFoundError, EmptyAnalysisFrame) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if not args.no_sample:
        frame = stratified_sample(frame, n=args.sample_size, seed=args.seed)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(out, index=False, encoding="utf-8", lineterminator="\n")

    conn = sqlite3.connect(f"file:{args.db}?mode=ro", uri=True)
    try:
        funnel = exclusion_funnel(conn, min_body=args.min_body)
    finally:
        conn.close()
    exclusions = Path(args.exclusions)
    exclusions.parent.mkdir(parents=True, exist_ok=True)
    funnel.to_csv(exclusions, index=False, encoding="utf-8")

    meta = {
        "data_version": DATA_VERSION,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "script_path": "src/data_processing/build_analysis_units.py",
        "script_sha": _script_sha(),
        "db_path": str(args.db),
        "min_body_chars": args.min_body,
        "rows_total": int(len(frame)),
        "rows_in_sample": int(frame["in_sample"].sum()),
        "seed": args.seed,
        "table_sha256": table_sha256(frame),
    }
    out.with_suffix(".meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    print(f"wrote {out} ({len(frame)} rows, {int(frame['in_sample'].sum())} sampled)")
    print(f"wrote {exclusions}")
    print(f"wrote {out.with_suffix('.meta.json')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
