"""Add puzzle-specific tests here as you implement each part."""

import pytest

from aoc.y2026.day12.solution import part1, part2


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##""",
            "19472200",
        ),
    ],
)
def test_part1(raw, expected):
    """Test part 1."""

    assert part1(raw) == expected


@pytest.mark.skip(reason="No part 2 for last day's puzzle")
@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """None""",
            None,
        ),
    ],
)
def test_part2(raw, expected):
    """Test part 2."""

    assert part2(raw) == expected
