"""Run a puzzle solution with a local input file."""

import argparse
import sys
from importlib import import_module
from pathlib import Path
from time import perf_counter

from aoc.cli import ROOT, parse_date


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    parser.add_argument(
        "--input", type=Path, help="override the default local input file"
    )
    args = parse_date(parser, argv)

    day = f"day{args.day:02d}"
    year_package = f"aoc.y{args.year}"
    day_package = f"{year_package}.{day}"
    module_name = f"{day_package}.solution"
    try:
        solution = import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name not in (year_package, day_package, module_name):
            raise
        print(f"No solution module for {args.year} day {args.day}.", file=sys.stderr)
        return 1

    path = (
        args.input
        if args.input is not None
        else ROOT / "inputs" / str(args.year) / f"{day}.txt"
    )
    try:
        raw = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeError) as error:
        print(f"Could not read input {path}: {error}", file=sys.stderr)
        return 1

    parts = ("1", "2") if args.part == "both" else (args.part,)
    status = 0
    for part in parts:
        solve = getattr(solution, f"part{part}")
        start = perf_counter()
        try:
            answer = solve(raw)
        except NotImplementedError:
            print(f"Part {part}: not implemented.", file=sys.stderr)
            status = 1
        else:
            elapsed = (perf_counter() - start) * 1000
            print(f"Part {part} ({elapsed:.3f} ms): {answer}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
