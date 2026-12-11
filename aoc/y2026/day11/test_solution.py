"""Add puzzle-specific tests here as you implement each part."""

import pytest

from aoc.y2026.day11.solution import part1, part2


@pytest.mark.parametrize(
    ("raw,expected"),
    [
        (
            """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359""",
            3545,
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
            """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359""",
            40,
        ),
        (
            """acc = acc + 1 if acc > 2025""",
            0,
        ),
        (
            """acc = acc + 2 if acc < 2026
acc = acc + 1 if acc < 2026""",
            3,
        ),
        (
            """acc = acc + -2 if acc > 2026
acc = acc + -1 if acc > 2026""",
            3,
        ),
    ],
)
def test_part2(raw, expected):
    """Test part 2."""

    assert part2(raw) == expected
