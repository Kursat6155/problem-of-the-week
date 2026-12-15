"""Machine check: every solution matches answers.json and the bold answer text."""

from __future__ import annotations

import json
import math
import re
from pathlib import Path

import pytest

from potw.data import load_answers, load_problems
from potw.solutions import SOLUTIONS

# Answers whose bold text is symbolic / formatted in a way that is not a plain
# scalar number (fractions, powers of ten, multiples of pi, ordered pairs).
# They are still verified numerically against src/potw/data/answers.json by the test below.
SKIP_PARSE_IDS = {6, 25, 27, 42, 45}

REPO_ROOT = Path(__file__).resolve().parents[1]
PROBLEMS = load_problems()
ANSWERS = load_answers()
ANSWERS_BY_ID = {entry["id"]: entry for entry in ANSWERS}
PROBLEMS_BY_ID = {problem["id"]: problem for problem in PROBLEMS}


def _assert_matches(expected, actual, tol: float) -> None:
    if isinstance(expected, list):
        assert isinstance(actual, (list, tuple))
        assert len(actual) == len(expected)
        for e, a in zip(expected, actual):
            _assert_matches(e, a, tol)
    else:
        assert isinstance(actual, (int, float))
        assert math.isclose(actual, expected, rel_tol=0.0, abs_tol=tol), (
            f"expected {expected} ± {tol}, got {actual}"
        )


def _parse_bold_number(answer_text: str) -> float:
    match = re.search(r"\\mathbf\{([^{}]*)\}", answer_text)
    assert match, f"No simple \\mathbf{{...}} block found in: {answer_text!r}"
    inner = match.group(1).replace("\\,", " ").replace("{,}", "")
    number = re.search(r"-?\d[\d,]*(?:\.\d+)?", inner)
    assert number, f"No numeric token in bold answer: {inner!r}"
    return float(number.group(0).replace(",", ""))


def test_bank_has_all_52_problems_and_solutions() -> None:
    expected_ids = list(range(1, 53))
    assert sorted(PROBLEMS_BY_ID) == expected_ids
    assert sorted(ANSWERS_BY_ID) == expected_ids
    assert sorted(SOLUTIONS) == expected_ids
    for problem in PROBLEMS:
        for key in ("id", "pillar", "title", "problem", "hint", "answer"):
            assert problem[key], f"Problem {problem['id']} missing {key}"
        assert problem["pillar"] in {"energy", "ai", "math"}


def test_answers_schema() -> None:
    for entry in ANSWERS:
        assert set(entry) == {"id", "value", "unit", "tol"}
        assert entry["tol"] > 0
        assert entry["unit"]


@pytest.mark.parametrize("problem_id", range(1, 53))
def test_solution_matches_recorded_answer(problem_id: int) -> None:
    entry = ANSWERS_BY_ID[problem_id]
    computed = SOLUTIONS[problem_id]()
    _assert_matches(entry["value"], computed, entry["tol"])


@pytest.mark.parametrize("problem_id", range(1, 53))
def test_recorded_answer_matches_bold_text(problem_id: int) -> None:
    if problem_id in SKIP_PARSE_IDS:
        pytest.skip(f"Problem {problem_id}: non-scalar bold answer (verified numerically)")
    entry = ANSWERS_BY_ID[problem_id]
    parsed = _parse_bold_number(PROBLEMS_BY_ID[problem_id]["answer"])
    _assert_matches(entry["value"], parsed, entry["tol"])


def test_skip_list_is_explicit_and_valid() -> None:
    assert SKIP_PARSE_IDS <= set(range(1, 53))
    assert len(ANSWERS) == 52
    # Sanity check that data file is valid JSON and the seed file is gone.
    raw = json.loads(
        (REPO_ROOT / "src" / "potw" / "data" / "problems.json").read_text(encoding="utf-8")
    )
    assert len(raw) == 52
    assert not (REPO_ROOT / "problems.seed.json").exists()
