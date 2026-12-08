"""Add puzzle-specific tests here as you implement each part."""

import pytest

from aoc.y2026.day07.solution import part1, part2


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""",
            "10185,13797",
        ),
    ],
)
def test_part1(raw, expected):
    """Test part 1."""

    assert part1(raw) == expected


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
X is between F and C""",
            "10185,13797",
        ),
    ],
)
def test_part2(raw, expected):
    """Test part 2."""

    assert part2(raw) == expected
