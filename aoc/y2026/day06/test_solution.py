"""Add puzzle-specific tests here as you implement each part."""

import pytest

from aoc.y2026.day06.solution import part1, part2


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""",
            "6",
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
            """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""",
            "12,22",
        ),
    ],
)
def test_part2(raw, expected):
    """Test part 2."""

    assert part2(raw) == expected
