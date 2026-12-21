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

Scaffolding adds missing Python, Rust, and Elixir templates and registers the
day with the Rust runner. Rerunning it preserves existing day files. Save your input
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

## Rust and Elixir

The Rust package in `rust/` and the Elixir Mix project in `elixir/` start with
empty 2026 Day 1 entry points. Use Cargo with rustfmt and Clippy, and Elixir
1.18 or later in the 1.x series with a compatible Erlang/OTP version. These
projects have no external dependencies.

From the repository root:

```sh
cargo test --manifest-path rust/Cargo.toml
cargo fmt --manifest-path rust/Cargo.toml --check
cargo clippy --manifest-path rust/Cargo.toml --all-targets -- -D warnings
(cd elixir && mix test && mix format --check-formatted)
```

All three languages use the same Day 1 example input in
`fixtures/2026/day01/example.txt`. The Rust and Elixir example tests carry over
the existing Python assertions. Remove the Rust `#[ignore]` or Elixir
`@tag skip:` for each part when you're ready to run its test.

Keep Day 1 notes in [the existing notes file](aoc/y2026/day01/notes.md) and
personal input in the ignored `inputs/2026/day01.txt`. To run the Elixir solution from the repository root:

```sh
(cd elixir && mix aoc.run 2026 1)
(cd elixir && mix aoc.run 2026 1 --part 1 --input ../fixtures/2026/day01/example.txt)
```

The runner defaults to both parts and reports elapsed time per part.
Relative `--input` paths are relative to the Mix working directory.
An absent part function or one returning `:not_implemented` is reported as
unimplemented. See `mix help aoc.run` from `elixir/` for usage.

### Run Rust solutions

From the repository root:

```sh
cargo run --manifest-path rust/Cargo.toml -- 2026 1
cargo run --manifest-path rust/Cargo.toml -- 2026 1 --part 2 --input fixtures/2026/day01/example.txt
```

The runner defaults to both parts and reads `inputs/YYYY/dayDD.txt`. A relative
`--input` path is resolved from the directory where you run the command.
New Rust templates return `None` until implemented. Return `Some(answer)`
when a part is ready. New Elixir templates return `:not_implemented`.

`cargo build --manifest-path rust/Cargo.toml` writes `rust/target/debug/aoc`
with Cargo's default target directory. With `--release`, the binary is
`rust/target/release/aoc`. Run the debug binary as
`./rust/target/debug/aoc 2026 1`.

## Debugging in VS Code

Add a breakpoint in the day's `solution.py`. Choose **Debug puzzle** in
**Run and Debug**, press F5, and supply the year, day, and part. The launch
configuration uses the default local input path. You can also debug individual
pytest tests from the Testing panel.

For Elixir, use ElixirLS and select **Debug Test** next to an ExUnit test or
from the Testing panel. To debug the full Elixir suite, choose **mix test** in
**Run and Debug**. Both use the Mix project in `elixir/`. If VS Code was already
open when the workspace settings changed, run **Developer: Reload Window**.

## Layout

- `aoc/runner.py` runs solution modules in `aoc/yYYYY/dayDD/`. Each day has
  solution entry points, a colocated test module, and notes.
- `scripts/new_day.py` creates day templates for all three languages.
- `inputs/` holds local puzzle input.
- `tests/` covers the infrastructure.
- `.github/workflows/` and `.vscode/` hold CI and editor configuration.

## AI assistance

[AGENTS.md](AGENTS.md) and [AI_RULES.md](AI_RULES.md) govern AI use. Level 0
defaults to infrastructure assistance. Puzzle-specific assistance requires
explicit permission, and Level 4 review also requires explicit confirmation
that the relevant part is solved.
