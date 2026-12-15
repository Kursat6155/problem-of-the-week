"""Command-line interface for problem-of-the-week."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

from .data import load_problems
from .render import render_archive, render_problem


def _find_problem(problems: list[dict], problem_id: int) -> dict:
    for problem in problems:
        if problem["id"] == problem_id:
            return problem
    raise SystemExit(f"Problem id {problem_id} not found (valid range 1–{len(problems)}).")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="potw",
        description="Weekly engineering micro-problems with machine-checked answers.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    show = sub.add_parser("show", help="Print one problem as Markdown.")
    group = show.add_mutually_exclusive_group(required=True)
    group.add_argument("--week", type=int, help="Week number (maps to problem id).")
    group.add_argument("--id", dest="problem_id", type=int, help="Problem id (1–52).")
    show.add_argument(
        "--no-answer",
        action="store_true",
        help="Hide the worked answer.",
    )

    archive = sub.add_parser("archive", help="Generate the Markdown archive (docs/index.md).")
    archive.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output path (default: docs/index.md in the current directory).",
    )

    lst = sub.add_parser("list", help="List all problems.")
    lst.add_argument("--pillar", choices=["energy", "ai", "math"], help="Filter by pillar.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    problems = load_problems()

    if args.command == "show":
        problem_id = args.week if args.week is not None else args.problem_id
        problem = _find_problem(problems, problem_id)
        sys.stdout.write(render_problem(problem, include_answer=not args.no_answer))
        return 0

    if args.command == "archive":
        output = args.output
        if output is None:
            output = Path("docs") / "index.md"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render_archive(problems), encoding="utf-8")
        print(f"Wrote {output}")
        return 0

    if args.command == "list":
        for problem in sorted(problems, key=lambda p: p["id"]):
            if args.pillar and problem["pillar"] != args.pillar:
                continue
            print(f"{problem['id']:>2}  [{problem['pillar']:>6}]  {problem['title']}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
