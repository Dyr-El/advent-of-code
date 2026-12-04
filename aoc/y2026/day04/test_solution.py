"""Add puzzle-specific tests here as you implement each part."""

import pytest

from aoc.y2026.day04.solution import part1, part2


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""",
            16,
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
            """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""",
            16,
        ),
    ],
)
def test_part2(raw, expected):
    """Test part 2."""

    assert part2(raw) == expected
