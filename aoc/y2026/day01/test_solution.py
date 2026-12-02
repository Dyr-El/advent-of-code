"""Add puzzle-specific tests here as you implement each part."""

from aoc.y2026.day01.solution import part1, part2

TEST_INPUT = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def test_part1():
    """Test part 1."""
    input_data = TEST_INPUT
    assert part1(input_data) == 186276


def test_part2():
    """Test part 2."""
    input_data = TEST_INPUT
    assert part2(input_data) == 193050
