"""Fixture-based tests for the GitSkills -> analysis-units pipeline.

The fixture database deliberately contains one row per filter that must be
dropped, plus a duplicate content group, so the test fails if any rule in
``docs/05_data_protocol.md`` §3.2 is silently changed.
"""

from __future__ import annotations

import sqlite3

import pandas as pd
import pytest

from src.data_processing.gitskills_query import (
    ANALYSIS_COLUMNS,
    allocate_strata,
    exclusion_funnel,
    load_analysis_units,
    stratified_sample,
)

SCHEMA = """
CREATE TABLE artifacts (
    repo_full_name TEXT,
    path TEXT,
    filename TEXT,
    file_sha TEXT,
    dedup_primary INTEGER,
    content TEXT,
    frontmatter_valid INTEGER,
    name TEXT,
    description TEXT,
    body_chars INTEGER,
    location_class TEXT,
    has_scripts INTEGER,
    has_references INTEGER,
    sibling_count INTEGER,
    sibling_bytes INTEGER,
    composition_truncated INTEGER,
    first_commit_at TEXT,
    last_commit_at TEXT,
    commit_count INTEGER
);
CREATE TABLE repos (
    full_name TEXT,
    stars INTEGER,
    language TEXT,
    license TEXT,
    is_fork INTEGER
);
"""

ROWS = [
    # (repo, path, filename, sha, dedup, content, fm_valid, body, location, scripts, trunc)
    ("a/one", "skills/x/SKILL.md", "SKILL.md", "aaaa000000", 1, "---\nname: x\n---\nbody", 1, 500, "canonical", 1, 0),
    ("b/two", "skills/x/SKILL.md", "SKILL.md", "aaaa000000", 0, None, 1, 500, "skills-dir", 1, 0),
    ("c/three", "other/y/SKILL.md", "SKILL.md", "bbbb000000", 1, "---\nname: y\n---\nbody", 1, 500, "other", 0, 0),
    ("d/four", "skills/z/SKILL.md", "SKILL.md", "cccc000000", 1, "stub", 1, 100, "skills-dir", 0, 0),
    ("e/five", "skills/l/SKILL.md", "SKILL.md", "dddd000000", 1, "no front matter", 0, 500, "skills-dir", 0, 0),
    ("f/six", "skills/s/skill.md", "skill.md", "eeee000000", 1, "---\nname: s\n---\nbody", 1, 300, "skills-dir", 0, 0),
    ("g/seven", "skills/t/SKILL.md", "SKILL.md", "ffff000000", 1, "---\nname: t\n---\nbody", 1, 300, "skills-dir", 1, 1),
    ("h/eight", "skills/e/SKILL.md", "SKILL.md", "1111000000", 1, "", 1, 300, "skills-dir", 0, 0),
]


@pytest.fixture()
def db_path(tmp_path):
    path = tmp_path / "fixture.db"
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    for row in ROWS:
        conn.execute(
            "INSERT INTO artifacts VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                row[0], row[1], row[2], row[3], row[4], row[5], row[6],
                row[3][:4], "desc", row[7], row[8], row[9], 0, 2, 10, row[10],
                "2026-01-01", "2026-02-01", 3,
            ),
        )
    conn.execute("INSERT INTO repos VALUES ('a/one', 10, 'Python', 'MIT', 0)")
    conn.execute("INSERT INTO repos VALUES ('b/two', 3, 'Shell', 'MIT', 0)")
    conn.execute("INSERT INTO repos VALUES ('c/three', 0, 'None', '', 0)")
    conn.executemany(
        "INSERT INTO repos VALUES (?, 1, 'Python', 'MIT', 0)",
        [("d/four",), ("e/five",), ("f/six",), ("g/seven",), ("h/eight",)],
    )
    conn.commit()
    conn.close()
    return path


def test_filters_keep_only_valid_representatives(db_path):
    frame = load_analysis_units(db_path)
    assert len(frame) == 2
    assert set(frame["file_sha"]) == {"aaaa000000", "bbbb000000"}
    assert list(frame.columns) == list(ANALYSIS_COLUMNS)


def test_copy_count_uses_all_occurrences(db_path):
    frame = load_analysis_units(db_path)
    first = frame.set_index("file_sha").loc["aaaa000000"]
    assert first["copy_count"] == 2
    assert first["repo_count"] == 2


def test_unit_id_is_derived_from_sha(db_path):
    frame = load_analysis_units(db_path)
    assert frame["unit_id"].str.match(r"^SK-[0-9a-f]{10}$").all()


def test_missing_database_is_an_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_analysis_units(tmp_path / "nope.db")


def test_exclusion_funnel_is_cumulative(db_path):
    conn = sqlite3.connect(db_path)
    try:
        funnel = exclusion_funnel(conn)
    finally:
        conn.close()
    assert funnel.iloc[0]["rows"] == len(ROWS)
    assert funnel.iloc[-1]["rows"] == 2
    assert (funnel["rows"].diff().dropna() <= 0).all()


def test_allocation_respects_floor_and_ceiling():
    alloc = allocate_strata({"a": 100, "b": 10}, n=50, min_per=6, max_per=40)
    assert alloc["a"] == 40
    assert alloc["b"] == 10
    assert sum(alloc.values()) == 50


def test_stratified_sample_draws_exact_size(db_path):
    frame = pd.concat([load_analysis_units(db_path)] * 40, ignore_index=True)
    frame["unit_id"] = [f"SK-{i:010x}" for i in range(len(frame))]
    frame["sample_stratum"] = ["s1", "s2"] * (len(frame) // 2)
    taken = stratified_sample(frame, n=10, seed=7, min_per=1, max_per=10)
    assert int(taken["in_sample"].sum()) == 10
    again = stratified_sample(frame, n=10, seed=7, min_per=1, max_per=10)
    assert taken["in_sample"].tolist() == again["in_sample"].tolist()
