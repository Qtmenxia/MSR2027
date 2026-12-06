"""GitSkills -> analysis units.

Implements the filter and de-duplication rules frozen in
``docs/05_data_protocol.md`` (DL-004, DL-011, DL-013).

The module knows only the columns it reads, so it can be exercised against a
small fixture database in the tests without the 44 GB release file.

Usage (library)::

    from src.data_processing.gitskills_query import load_analysis_units
    df = load_analysis_units("data/raw/gitskills/agent_skills_sample.db")
"""

from __future__ import annotations

import hashlib
import sqlite3
from pathlib import Path
from typing import Iterable

import pandas as pd

DATA_VERSION = "gitskills-v1.0.0-2026-07"
MIN_BODY_CHARS = 200

#: Columns of the canonical analysis table. The paper and every downstream
#: script refer to these names only.
ANALYSIS_COLUMNS: tuple[str, ...] = (
    "unit_id",
    "file_sha",
    "repo_full_name",
    "path",
    "name",
    "description",
    "body_chars",
    "location_class",
    "has_scripts",
    "has_references",
    "sibling_count",
    "sibling_bytes",
    "first_commit_at",
    "last_commit_at",
    "commit_count",
    "copy_count",
    "repo_count",
    "repo_stars",
    "repo_language",
    "repo_license",
    "repo_is_fork",
    "in_sample",
    "sample_stratum",
    "data_version",
)

_UNITS_SQL = """
WITH copies AS (
    SELECT file_sha,
           COUNT(*)                    AS copy_count,
           COUNT(DISTINCT repo_full_name) AS repo_count
    FROM artifacts
    GROUP BY file_sha
)
SELECT
    a.repo_full_name            AS repo_full_name,
    a.path                      AS path,
    a.file_sha                  AS file_sha,
    COALESCE(a.name, '')        AS name,
    COALESCE(a.description, '') AS description,
    a.body_chars                AS body_chars,
    a.location_class            AS location_class,
    COALESCE(a.has_scripts, 0)  AS has_scripts,
    COALESCE(a.has_references, 0) AS has_references,
    COALESCE(a.sibling_count, 0)  AS sibling_count,
    COALESCE(a.sibling_bytes, 0)  AS sibling_bytes,
    a.first_commit_at           AS first_commit_at,
    a.last_commit_at            AS last_commit_at,
    COALESCE(a.commit_count, 0) AS commit_count,
    COALESCE(r.stars, 0)        AS repo_stars,
    COALESCE(r.language, '')    AS repo_language,
    COALESCE(r.license, '')     AS repo_license,
    COALESCE(r.is_fork, 0)      AS repo_is_fork,
    c.copy_count                AS copy_count,
    c.repo_count                AS repo_count
FROM artifacts AS a
JOIN repos    AS r ON r.full_name = a.repo_full_name
JOIN copies   AS c ON c.file_sha  = a.file_sha
WHERE a.dedup_primary        = 1
  AND a.content IS NOT NULL
  AND length(a.content)      > 0
  AND a.frontmatter_valid    = 1
  AND a.filename             = 'SKILL.md'
  AND a.composition_truncated = 0
  AND a.body_chars           >= :min_body
ORDER BY a.repo_full_name, a.path
"""

_FUNNEL_STEPS: tuple[tuple[str, str], ...] = (
    ("occurrences", "1 = 1"),
    ("representative", "dedup_primary = 1"),
    ("has_content", "content IS NOT NULL AND length(content) > 0"),
    ("valid_frontmatter", "frontmatter_valid = 1"),
    ("exact_basename", "filename = 'SKILL.md'"),
    ("untruncated_listing", "composition_truncated = 0"),
    ("body_length", "body_chars >= :min_body"),
)


class EmptyAnalysisFrame(RuntimeError):
    """Raised when the filters remove every row (almost always a wrong DB)."""


def unit_id_for(file_sha: str) -> str:
    """Stable, human-readable identifier derived from the content hash."""
    return "SK-" + file_sha[:10]


def exclusion_funnel(conn: sqlite3.Connection, min_body: int = MIN_BODY_CHARS) -> pd.DataFrame:
    """Count rows surviving each filter, cumulatively (docs/05 §3.2)."""
    rows = []
    previous = None
    predicates: list[str] = []
    for name, predicate in _FUNNEL_STEPS:
        predicates.append(predicate)
        where = " AND ".join(predicates)
        sql = f"SELECT COUNT(*) FROM artifacts WHERE {where}"
        count = int(conn.execute(sql, {"min_body": min_body}).fetchone()[0])
        rows.append(
            {
                "step": name,
                "predicate": where,
                "rows": count,
                "removed": 0 if previous is None else previous - count,
            }
        )
        previous = count
    return pd.DataFrame(rows)


def load_analysis_units(
    db_path: str | Path,
    min_body: int = MIN_BODY_CHARS,
) -> pd.DataFrame:
    """Return the analysis-unit table for a GitSkills SQLite database."""
    db_path = Path(db_path)
    if not db_path.exists():
        raise FileNotFoundError(
            f"GitSkills database not found: {db_path}. See docs/05_data_protocol.md §8 "
            "for the HTTPS download instructions; this script never fabricates data."
        )

    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        frame = pd.read_sql_query(_UNITS_SQL, conn, params={"min_body": min_body})
    finally:
        conn.close()

    if frame.empty:
        raise EmptyAnalysisFrame(
            "No rows survived the analysis-unit filters. Check that you opened the "
            "GitSkills release (tables artifacts/repos), not an unrelated database."
        )

    frame["unit_id"] = frame["file_sha"].map(unit_id_for)
    frame["data_version"] = DATA_VERSION
    for column in ("has_scripts", "has_references", "repo_is_fork"):
        frame[column] = frame[column].astype(int)
    frame["in_sample"] = 0
    frame["sample_stratum"] = (
        frame["location_class"].astype(str)
        + "|scripts="
        + frame["has_scripts"].astype(str)
        + "|q="
        + frame["copy_count"].map(copy_quartile).astype(str)
    )
    return frame.loc[:, list(ANALYSIS_COLUMNS)]


def copy_quartile(count: int) -> int:
    """Coarse copy-count bucket used as a stratification variable."""
    if count <= 1:
        return 1
    if count <= 2:
        return 2
    if count <= 5:
        return 3
    return 4


def allocate_strata(
    counts: dict[str, int],
    n: int,
    min_per: int = 6,
    max_per: int = 40,
) -> dict[str, int]:
    """Proportional allocation with a floor and a ceiling (docs/05 §3.4).

    Deterministic: the remainder is handed out by largest quota deficit, so the
    same inputs always give the same allocation.
    """
    total = sum(counts.values())
    target = min(n, total)
    quota = {k: target * c / total for k, c in counts.items()} if total else {}

    alloc = {
        k: max(min_per, int(quota[k])) if counts[k] >= min_per else counts[k]
        for k in counts
    }
    for k in counts:
        alloc[k] = min(alloc[k], max_per, counts[k])

    guard = 0
    while sum(alloc.values()) < target:
        candidates = [k for k in counts if alloc[k] < min(max_per, counts[k])]
        if not candidates:
            break
        best = max(candidates, key=lambda k: (quota[k] - alloc[k], counts[k]))
        alloc[best] += 1
        guard += 1
        if guard > 10_000:
            break

    while sum(alloc.values()) > target:
        floor_k = {k: (min_per if counts[k] >= min_per else counts[k]) for k in counts}
        candidates = [k for k in counts if alloc[k] > floor_k[k]]
        if not candidates:
            break
        worst = max(candidates, key=lambda k: (alloc[k] - quota[k], -counts[k]))
        alloc[worst] -= 1
        guard += 1
        if guard > 10_000:
            break
    return alloc


def stratified_sample(
    frame: pd.DataFrame,
    n: int = 400,
    seed: int = 20261206,
    min_per: int = 6,
    max_per: int = 40,
    stratum_column: str = "sample_stratum",
) -> pd.DataFrame:
    """Return ``frame`` with ``in_sample`` set on the stratified draw."""
    if stratum_column not in frame.columns:
        raise KeyError(f"missing stratum column: {stratum_column}")

    counts = frame[stratum_column].value_counts().to_dict()
    alloc = allocate_strata(counts, n=n, min_per=min_per, max_per=max_per)

    rng = pd.Series(range(len(frame))).sample(frac=1.0, random_state=seed).to_numpy()
    shuffled = frame.iloc[rng]

    picked: list[int] = []
    for stratum, take in alloc.items():
        if take <= 0:
            continue
        subset = shuffled[shuffled[stratum_column] == stratum].head(take)
        picked.extend(subset.index.tolist())

    out = frame.copy()
    out["in_sample"] = 0
    out.loc[out.index.isin(picked), "in_sample"] = 1
    return out


def table_sha256(frame: pd.DataFrame) -> str:
    """Stable hash of a table's content (for the .meta.json provenance block)."""
    payload = frame.to_csv(index=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def iter_analysis_columns() -> Iterable[str]:
    return iter(ANALYSIS_COLUMNS)
