"""Add puzzle-specific tests here as you implement each part."""

"""Add puzzle-specific tests here as you implement each part."""

import pytest  # noqa: E402

from aoc.y2026.day05.solution import part1, part2  # noqa: E402


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """[9] [*9] [/2] [1->9] [oct] [bksp]""",
            4268,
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
            """[9] [*9] [/2] [1->9] [oct] [bksp]""",
            35332647,
        ),
    ],
)
def test_part2(raw, expected):
    """Test part 2."""

    assert part2(raw) == expected
