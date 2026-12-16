# problem-of-the-week

One engineering micro-problem every week — energy, AI and mathematics — with hints, worked answers and machine-checked solutions.

[![CI](https://github.com/Kursat6155/problem-of-the-week/actions/workflows/ci.yml/badge.svg)](https://github.com/Kursat6155/problem-of-the-week/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)

![Problem counts by pillar](docs/img/pillar_chart.png)

*Illustrative chart generated from the 52-problem bank in `src/potw/data/problems.json` by
`examples/pillar_chart.py`.*


📄 **Project poster:** [PDF](docs/poster/poster.pdf) · [PNG](docs/poster/poster.png) — one-page summary of motivation, method, results and limitations.

## Why

Short, self-contained engineering problems are a good way to keep numerical and
analytical skills sharp, but a growing problem bank drifts out of sync with its
answers. This repository keeps 52 reviewed micro-problems across energy, AI and
mathematics together with:

- an executable Python reference solution for every problem,
- recorded numeric answers with explicit tolerances (`src/potw/data/answers.json`),
- a test suite that checks both the executable solution and the bold answer text
  rendered in each problem statement.

It is a spin-out of the weekly problem feature on
[Kürşat Deniz's GitHub profile](https://github.com/Kursat6155).

## Install

```bash
pip install git+https://github.com/Kursat6155/problem-of-the-week
```

For development (editable install with `pytest` and `ruff`):

```bash
git clone https://github.com/Kursat6155/problem-of-the-week
cd problem-of-the-week
python3 -m venv .venv && . .venv/bin/activate
pip install -e '.[dev]'
```

## Quickstart

```python
from potw import SOLUTIONS, load_problems

problems = load_problems()
first = problems[0]
print(first["title"])           # Fuel-cell stack output
print(SOLUTIONS[first["id"]]())  # 2.1
```

The API is deliberately small:

- `potw.load_problems()` loads the 52 problems from `src/potw/data/problems.json`.
- `potw.load_answers()` loads the reference values from `src/potw/data/answers.json`.
- `potw.SOLUTIONS` maps every problem id (1–52) to a callable that recomputes
  the answer from the problem's givens.

### CLI

Week `N` maps one-to-one to problem id `N` (52 weeks, 52 problems).

```bash
# Show a problem as Markdown, including a collapsible worked answer
potw show --week 1
potw show --id 1

# Hide the answer
potw show --week 7 --no-answer

# List problems (optionally filtered by pillar)
potw list
potw list --pillar energy

# Regenerate the GitHub Pages-ready archive (default: docs/index.md)
potw archive
potw archive --output /tmp/index.md
```

## This week's problem example

**Week 1 — Fuel-cell stack output** (energy)

> A hydrogen fuel-cell stack has 60 cells in series. Each cell outputs 0.70 V at a
> current of 50 A. What is the total stack power in kW?
>
> **Hint:** Cells in series add voltage; power is voltage times current.

<details>
<summary><strong>Show answer</strong></summary>

$P = 0.70 \times 60 \times 50 = 2100\,\text{W} = \mathbf{2.1\,kW}$.

</details>

The archive of all 52 problems, grouped by pillar with expandable answers, is in
[`docs/index.md`](docs/index.md).

## How the machine-checking works

1. `src/potw/solutions.py` contains one small function per problem id (`p001` …
   `p052`). Each function recomputes its answer from the givens using only the
   standard library (`math`). Symbolic results such as $7\pi/3$, $36\pi$ and the
   pair $(3, 2)$ are returned numerically or as a numeric tuple.
2. `src/potw/data/answers.json` records the expected value, unit and tolerance for every
   id, for example `{"id": 1, "value": 2.1, "unit": "kW", "tol": 0.05}`.
3. `tests/test_solutions.py` is parametrised over all 52 ids. For every problem it:
   - runs the solution function and compares the result with `src/potw/data/answers.json`
     within the recorded tolerance, and
   - extracts the bold `\mathbf{...}` number from the problem's answer text in
     `src/potw/data/problems.json` and checks it is consistent with the recorded answer.

   A small explicit list (`SKIP_PARSE_IDS = {6, 25, 27, 42, 45}`) covers
   answers whose bold form is a fraction, a power of ten, a multiple of π or an
   ordered pair; those are still verified numerically against `src/potw/data/answers.json`.
4. Additional tests check rendering, the CLI and that the committed
   `docs/index.md` matches the renderer output.

If you edit a problem or a solution, run:

```bash
ruff check .
pytest -q
```

## Features

- 52 reviewed micro-problems: 18 energy, 17 AI and 17 mathematics.
- Executable reference solution for every id in `SOLUTIONS`.
- Numeric answer ledger with per-problem tolerances.
- Machine check tying solutions, `src/potw/data/answers.json` and the bold answer text together.
- Markdown renderer and `potw` CLI (`show`, `list`, `archive`).
- GitHub Pages-ready archive in `docs/index.md`.
- Pillar distribution chart generated by `examples/pillar_chart.py`.

## Assumptions & limitations

- The bank is a fixed, curated set of 52 problems; week numbers are simply mapped
  to problem ids and there is no automatic weekly scheduling.
- Displayed answers are rounded to the precision stated in each problem. The
  recorded tolerance reflects that displayed precision, so the solution check is
  a sanity check against the printed answer rather than a proof of uniqueness.
- Symbolic answers are represented numerically (for example `7*pi/3 ≈ 7.3304`
  and the solution pair `(3, 2)` as `[3.0, 2.0]` in `src/potw/data/answers.json`). The bold-text
  parser intentionally skips those five non-scalar answers, listed explicitly in
  the tests.
- Units are recorded as descriptive strings and are not machine-converted.
- `matplotlib` is a runtime dependency so that the figure script runs after a
  plain install; the `potw` package itself only uses the standard library.
- This is a problem bank and reference toolkit, not an autograder or learning
  platform.

## Project structure

```text
problem-of-the-week/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── problem_submission.md
│   └── workflows/ci.yml
├── CHANGELOG.md
├── CITATION.cff
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── docs/
│   ├── img/pillar_chart.png
│   └── index.md              # generated archive (potw archive)
├── examples/
│   └── pillar_chart.py
├── pyproject.toml
├── src/potw/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── data/
│   │   ├── __init__.py
│   │   ├── answers.json      # expected value, unit and tolerance per id
│   │   └── problems.json     # 52 reviewed problems
│   ├── render.py
│   └── solutions.py
└── tests/
    ├── test_render_cli.py
    └── test_solutions.py
```

## Contributing

Community submissions are welcome. To propose a new problem, open an issue using
the [problem submission template](https://github.com/Kursat6155/problem-of-the-week/issues/new?template=problem_submission.md)
and include the title, pillar, problem statement, hint, answer with working, and
source or derivation. See [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow and
local checks. Please do not include invented statistics, results or citations.

## Citation

If you use this repository or its problem bank, please cite it using the metadata
in [`CITATION.cff`](CITATION.cff):

```bibtex
@misc{deniz2026potw,
  author = {Deniz, Kürşat},
  title = {problem-of-the-week},
  year = {2026},
  version = {0.1.0},
  howpublished = {\url{https://github.com/Kursat6155/problem-of-the-week}}
}
```

## Author

**Kürşat Deniz**

- GitHub: [@Kursat6155](https://github.com/Kursat6155)
- Website: [kursatdeniz.me](https://kursatdeniz.me)
