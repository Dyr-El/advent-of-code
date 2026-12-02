# Advent of Code

A multi-year Python workspace for solving Advent of Code independently. The
initial workspace contains empty templates for 2026 days 1 and 2.

## Setup

From the repository root, use uv to sync the project-local environment with
Python 3.13 and the locked development dependencies:

```sh
uv sync --locked --managed-python
```

Open this folder in VS Code. The workspace recommends Python, Python Debugger,
and Ruff. If VS Code already has an interpreter selected for the folder, use
**Python: Select Interpreter** and choose `.venv/bin/python`.

## Scaffold and run a day

```sh
uv run -m scripts.new_day 2026 2
uv run -m aoc.runner 2026 2
uv run -m aoc.runner 2026 2 --part 1
uv run -m aoc.runner 2026 2 --part both --input ~/private/sample.txt
```

Scaffolding can be rerun safely. It creates only missing files. Save your input
manually as `inputs/2026/day02.txt`, using the corresponding year and two-digit
day for other puzzles. Keep all personal puzzle inputs under the ignored
`inputs/` directory or outside the repository. Keep session cookies, tokens,
credentials, and puzzle descriptions out of version control.

The runner passes the UTF-8 input to each selected part as a string, preserving
whitespace and line endings. It prints each completed part's answer and elapsed
time. Missing files and unimplemented parts produce a diagnostic and an exit
status of 1. When running both parts, an unimplemented part still allows the
other part to run.

## Tests and checks

Add pytest test functions to the day's `test_solution.py`. Import `part1` or
`part2` from the neighboring `solution.py` with a relative import, pass the input
string directly, and assert the returned answer. Empty test modules are valid.
Put infrastructure tests in `tests/`.

```sh
uv run --locked pytest
uv run --locked pytest aoc/y2026/day02
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Use `uv run ruff format .` to apply formatting. GitHub Actions runs the same
test, lint, and format checks using the lockfile.

## Debugging in VS Code

Add a breakpoint in the day's `solution.py`. Choose **Debug puzzle** in
**Run and Debug**, press F5, and supply the year, day, and part. The launch
configuration uses the default local input path. You can also debug individual
pytest tests from the Testing panel.

## Layout

- `aoc/runner.py` runs solution modules in `aoc/yYYYY/dayDD/`. Each day has
  solution entry points, a colocated test module, and notes.
- `scripts/new_day.py` creates day templates.
- `inputs/` holds local puzzle input.
- `tests/` covers the infrastructure.
- `.github/workflows/` and `.vscode/` hold CI and editor configuration.

## AI assistance

[AGENTS.md](AGENTS.md) and [AI_RULES.md](AI_RULES.md) govern AI use. Level 0
defaults to infrastructure assistance. Puzzle-specific assistance requires
explicit permission, and Level 4 review also requires explicit confirmation
that the relevant part is solved.
