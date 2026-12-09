"""Add puzzle-specific tests here as you implement each part."""

import pytest

from aoc.y2026.day09.solution import part1, part2


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """...#..
......
F...F.
L..7..
......
...#..""",
            290521,
        ),
        (
            """F-7
|#|
L-J""",
            50104,
        ),
        (
            """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""",
            1853455,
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
            """F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J""",
            2663193,
        ),
        (
            """...#..
......
F...F.
L..7..
......
...#..""",
            662985,
        ),
        (
            """F-7
|#|
L-J""",
            50104,
        ),
        (
            """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""",
            2663193,
        ),
    ],
)
def test_part2(raw, expected):
    """Test part 2."""

    assert part2(raw) == expected
