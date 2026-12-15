# Contributing

Thank you for considering a contribution to `problem-of-the-week`.

## Submitting a new problem

1. Open an issue using the **Problem submission** template
   (`.github/ISSUE_TEMPLATE/problem_submission.md`).
2. Include:
   - a short title,
   - the pillar (`energy`, `ai` or `math`),
   - the self-contained problem statement with all givens,
   - one helpful hint,
   - the worked answer with the final value in bold,
   - the source or a complete derivation.
3. Please submit only original or properly attributed problems. Do not invent
   statistics, research results or citations.

## Submitting a code change

1. Fork the repository and create a feature branch.
2. Set up an environment:

   ```bash
   python3 -m venv .venv && . .venv/bin/activate
   pip install -e '.[dev]'
   ```

3. If you add or edit a problem, update all three places consistently:
   - `src/potw/data/problems.json` (statement, hint, answer text),
   - `src/potw/data/answers.json` (expected numeric value, unit, tolerance),
   - `src/potw/solutions.py` (a function that recomputes the value, plus the
     `SOLUTIONS` registry).
4. Regenerate the archive and figure if needed:

   ```bash
   potw archive
   python examples/pillar_chart.py
   ```

5. Run the checks:

   ```bash
   ruff check .
   pytest -q
   ```

6. Open a pull request describing the change and the checks you ran.

## Style

- Python 3.10+, line length 100, `ruff` rules `E`, `F`, `I`.
- Keep runtime code dependency-light; use the standard library where practical.
- Tests must compare against worked reference values with tolerances.
- Be clear about what is illustrative versus derived.
