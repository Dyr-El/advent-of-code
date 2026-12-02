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


def scaffold(root: Path, year: int, day: int) -> list[Path]:
    year_dir = root / "aoc" / f"y{year}"
    day_dir = year_dir / f"day{day:02d}"
    day_dir.mkdir(parents=True, exist_ok=True)
    (root / "inputs" / str(year)).mkdir(parents=True, exist_ok=True)

    files = {
        year_dir / "__init__.py": "",
        day_dir / "__init__.py": "",
        day_dir / "solution.py": SOLUTION,
        day_dir / "test_solution.py": TESTS,
        day_dir / "notes.md": f"# {year} Day {day}\n",
    }
    created = []
    for path, content in files.items():
        try:
            with path.open("x", encoding="utf-8") as file:
                file.write(content)
        except FileExistsError:
            if not path.is_file():
                raise
        else:
            created.append(path)
    return created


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
