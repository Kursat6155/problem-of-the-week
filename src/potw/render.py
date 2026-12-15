"""Markdown rendering for single problems and the docs archive."""

from __future__ import annotations

from typing import Any

PILLAR_ORDER = ["energy", "ai", "math"]
PILLAR_LABELS = {
    "energy": "Energy",
    "ai": "AI",
    "math": "Mathematics",
}


def render_problem(problem: dict[str, Any], *, include_answer: bool = True) -> str:
    """Render one problem as Markdown."""

    lines = [
        f"### Week {problem['id']} — {problem['title']}",
        "",
        f"**Pillar:** {problem['pillar']}",
        "",
        problem["problem"],
        "",
        f"> **Hint:** {problem['hint']}",
        "",
    ]
    if include_answer:
        lines.extend(
            [
                "<details>",
                "<summary><strong>Show answer</strong></summary>",
                "",
                problem["answer"],
                "",
                "</details>",
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def render_archive(problems: list[dict[str, Any]]) -> str:
    """Render the full archive as a GitHub Pages-ready Markdown page."""

    lines = [
        "# Problem of the Week — Archive",
        "",
        "One engineering micro-problem every week — energy, AI and mathematics — "
        "with hints, worked answers and machine-checked solutions.",
        "",
        "Every problem below is backed by an executable solution in "
        "`src/potw/solutions.py` and recorded in `src/potw/data/answers.json`. "
        "The test suite checks every answer against these reference values.",
        "",
        "Part of [Kürşat Deniz's](https://github.com/Kursat6155) weekly problem series. "
        "Repository: [Kursat6155/problem-of-the-week]"
        "(https://github.com/Kursat6155/problem-of-the-week).",
        "",
    ]
    present = {p["pillar"] for p in problems}
    pillars = [p for p in PILLAR_ORDER if p in present]
    pillars.extend(sorted(present - set(pillars)))

    for pillar in pillars:
        subset = sorted((p for p in problems if p["pillar"] == pillar), key=lambda p: p["id"])
        label = PILLAR_LABELS.get(pillar, pillar.title())
        lines.extend(
            [
                f"## {label} ({len(subset)} problems)",
                "",
            ]
        )
        for problem in subset:
            lines.extend(
                [
                    f"### Week {problem['id']} — {problem['title']}",
                    "",
                    problem["problem"],
                    "",
                    f"**Hint:** {problem['hint']}",
                    "",
                    "<details>",
                    f"<summary>Show answer (Week {problem['id']})</summary>",
                    "",
                    problem["answer"],
                    "",
                    "</details>",
                    "",
                ]
            )
    return "\n".join(lines).rstrip() + "\n"
