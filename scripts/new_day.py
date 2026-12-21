"""Create empty solution, test, and notes files for a puzzle day."""

import argparse
import sys
from pathlib import Path

from aoc.cli import ROOT, parse_date

SOLUTION = '''"""Puzzle solution entry points."""


def part1(raw: str) -> int | str:
    raise NotImplementedError


def part2(raw: str) -> int | str:
    raise NotImplementedError
'''

TESTS = '''"""Add puzzle-specific tests here as you implement each part."""
'''

RUST_SOLUTION = """pub fn part1(_raw: &str) -> Option<i64> {
    None
}

pub fn part2(_raw: &str) -> Option<i64> {
    None
}
"""

ELIXIR_SOLUTION = """defmodule {module} do
  @spec part1(String.t()) :: integer() | :not_implemented
  def part1(_raw), do: :not_implemented

  @spec part2(String.t()) :: integer() | :not_implemented
  def part2(_raw), do: :not_implemented
end
"""

ELIXIR_TESTS = """defmodule {module}Test do
  use ExUnit.Case, async: true

  # Add puzzle-specific tests as you implement each part.
end
"""


def scaffold(root: Path, year: int, day: int) -> list[Path]:
    year_name = f"y{year}"
    day_name = f"day{day:02d}"
    year_dir = root / "aoc" / year_name
    day_dir = year_dir / day_name
    rust_src = root / "rust/src"
    elixir = root / "elixir"
    module = f"Aoc.Y{year}.Day{day:02d}"
    (root / "inputs" / str(year)).mkdir(parents=True, exist_ok=True)

    files = {
        year_dir / "__init__.py": "",
        day_dir / "__init__.py": "",
        day_dir / "solution.py": SOLUTION,
        day_dir / "test_solution.py": TESTS,
        day_dir / "notes.md": f"# {year} Day {day}\n",
        rust_src / year_name / f"{day_name}.rs": RUST_SOLUTION,
        elixir / "lib/aoc" / year_name / f"{day_name}.ex": ELIXIR_SOLUTION.format(
            module=module
        ),
        elixir / "test/aoc" / year_name / f"{day_name}_test.exs": ELIXIR_TESTS.format(
            module=module
        ),
    }
    created = []
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with path.open("x", encoding="utf-8") as file:
                file.write(content)
        except FileExistsError:
            if not path.is_file():
                raise
        else:
            created.append(path)

    register_rust_day(rust_src, year, day, year_name, day_name)
    return created


def register_rust_day(
    src: Path, year: int, day: int, year_name: str, day_name: str
) -> None:
    runner = src / "main.rs"
    source = runner.read_text(encoding="utf-8")
    marker = "        // Scaffolded days go here.\n"
    if source.count(marker) != 1:
        raise OSError(f"Could not locate the Rust dispatch table in {runner}")

    for path, declaration in (
        (src / "lib.rs", f"pub mod {year_name};"),
        (src / f"{year_name}.rs", f"pub mod {day_name};"),
    ):
        existing = path.read_text(encoding="utf-8") if path.exists() else ""
        if declaration not in existing.splitlines():
            path.write_text(
                f"{existing.rstrip()}\n{declaration}\n".lstrip("\n"), encoding="utf-8"
            )

    if f"        ({year}, {day}) =>" not in source:
        module = f"aoc::{year_name}::{day_name}"
        entry = f"        ({year}, {day}) => [{module}::part1, {module}::part2],\n"
        runner.write_text(source.replace(marker, entry + marker), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    args = parse_date(argparse.ArgumentParser(description=__doc__), argv)
    try:
        created = scaffold(ROOT, args.year, args.day)
    except OSError as error:
        print(f"Could not scaffold day: {error}", file=sys.stderr)
        return 1

    if not created:
        print("Day files already exist.")
    for path in created:
        print(f"Created {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
