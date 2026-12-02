"""Puzzle solution entry points."""

from collections import Counter
from math import prod


def part1(raw: str) -> int | str:
    """Solve part 1."""
    data = [int(x) for x in raw.splitlines()]
    counts = Counter(data)
    return prod(k for k, _ in counts.most_common(3))


def part2(raw: str) -> int | str:
    data = [int(x) for x in raw.splitlines()]
    counts = Counter(data)
    return prod(k for k, _ in counts.most_common()[-3:])
