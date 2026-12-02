"""Shared argument parsing for the Advent of Code commands."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def parse_date(
    parser: argparse.ArgumentParser, argv: list[str] | None
) -> argparse.Namespace:
    parser.add_argument("year", type=int, help="Advent of Code year (2015–9999)")
    parser.add_argument("day", type=int, help="December day (1–25)")
    args = parser.parse_args(argv)
    if not 2015 <= args.year <= 9999:
        parser.error("year must be between 2015 and 9999")
    if not 1 <= args.day <= 25:
        parser.error("day must be between 1 and 25")
    return args
