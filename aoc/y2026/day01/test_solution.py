"""Add puzzle-specific tests here as you implement each part."""

from pathlib import Path

from aoc.y2026.day01.solution import part1, part2

TEST_INPUT = (
    Path(__file__).resolve().parents[3] / "fixtures/2026/day01/example.txt"
).read_text(encoding="utf-8")


def test_part1():
    """Test part 1."""
    input_data = TEST_INPUT
    assert part1(input_data) == 186276


def test_part2():
    """Test part 2."""
    input_data = TEST_INPUT
    assert part2(input_data) == 193050
