"""Add puzzle-specific tests here as you implement each part."""

import pytest

from aoc.y2026.day08.solution import part1, part2


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """Seed: abcde
Password start: 60
Password length: 8""",
            "dceacbed",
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
            """Seed: abcde
Password start: 60
Password length: 8""",
            "edebcaac",
        ),
    ],
)
def test_part2(raw, expected):
    """Test part 2."""

    assert part2(raw) == expected
