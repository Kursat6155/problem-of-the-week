"""Tests for Markdown rendering, archive generation and the CLI."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from potw.cli import main
from potw.data import load_problems
from potw.render import render_archive, render_problem

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_render_problem_contains_all_parts() -> None:
    problem = load_problems()[0]
    md = render_problem(problem)
    assert problem["title"] in md
    assert problem["problem"] in md
    assert problem["hint"] in md
    assert problem["answer"] in md
    assert "<details>" in md and "</details>" in md


def test_render_problem_without_answer() -> None:
    problem = load_problems()[0]
    md = render_problem(problem, include_answer=False)
    assert "<details>" not in md
    assert problem["answer"] not in md


def test_archive_groups_by_pillar_and_includes_52() -> None:
    problems = load_problems()
    archive = render_archive(problems)
    assert archive.startswith("# Problem of the Week — Archive")
    for heading in ("## Energy", "## AI", "## Mathematics"):
        assert heading in archive
    headings = [line for line in archive.splitlines() if line.startswith("### Week ")]
    assert len(headings) == 52
    assert archive.count("<details>") == 52
    assert archive.count("</details>") == 52


def test_cli_show_by_week_and_id(capsys) -> None:
    assert main(["show", "--week", "1"]) == 0
    week_out = capsys.readouterr().out
    assert "Week 1 — Fuel-cell stack output" in week_out
    assert main(["show", "--id", "1"]) == 0
    id_out = capsys.readouterr().out
    assert week_out == id_out


def test_cli_show_unknown_id_exits() -> None:
    try:
        main(["show", "--id", "999"])
    except SystemExit as exc:
        assert "not found" in str(exc)
    else:
        raise AssertionError("Expected SystemExit for unknown problem id")


def test_cli_archive_writes_output(tmp_path: Path, capsys) -> None:
    target = tmp_path / "nested" / "index.md"
    assert main(["archive", "--output", str(target)]) == 0
    assert target.is_file()
    text = target.read_text(encoding="utf-8")
    assert text.count("<details>") == 52
    assert str(target) in capsys.readouterr().out


def test_committed_archive_matches_renderer() -> None:
    archived = REPO_ROOT / "docs" / "index.md"
    assert archived.is_file()
    assert archived.read_text(encoding="utf-8") == render_archive(load_problems())


def test_cli_show_from_another_cwd(tmp_path: Path) -> None:
    env = {key: value for key, value in os.environ.items() if key != "POTW_DATA_DIR"}
    result = subprocess.run(
        [sys.executable, "-m", "potw", "show", "--id", "5"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "Week 5 — Softmax probability" in result.stdout


def test_cli_list_pillar_filter(capsys) -> None:
    assert main(["list", "--pillar", "energy"]) == 0
    lines = [line for line in capsys.readouterr().out.splitlines() if line.strip()]
    assert len(lines) == 18
    assert all("[energy]" in line for line in lines)
