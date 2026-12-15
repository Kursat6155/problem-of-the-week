"""Generate a small bar chart of problem counts per pillar into docs/img/."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from potw.data import load_problems  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FILE = REPO_ROOT / "docs" / "img" / "pillar_chart.png"

ORDER = ["energy", "ai", "math"]
LABELS = {"energy": "Energy", "ai": "AI", "math": "Mathematics"}
COLORS = {"energy": "#E8803F", "ai": "#3FA7E8", "math": "#E8803F"}


def main() -> None:
    problems = load_problems()
    counts = {pillar: 0 for pillar in ORDER}
    for problem in problems:
        counts[problem["pillar"]] = counts.get(problem["pillar"], 0) + 1

    names = [LABELS[p] for p in ORDER]
    values = [counts[p] for p in ORDER]

    fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=160)
    bars = ax.bar(names, values, color=[COLORS[p] for p in ORDER], width=0.55)
    for bar, value in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.25,
            str(value),
            ha="center",
            va="bottom",
            fontsize=11,
            fontweight="bold",
            color="#333333",
        )
    ax.set_ylabel("Number of problems")
    ax.set_title("Problem bank by pillar (52 problems total)")
    ax.set_ylim(0, max(values) + 4)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.25, linewidth=0.8)
    ax.set_axisbelow(True)
    fig.tight_layout()

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT_FILE, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
