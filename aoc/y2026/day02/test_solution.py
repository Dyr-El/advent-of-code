"""Add puzzle-specific tests here as you implement each part."""

from aoc.y2026.day02.solution import part1, part2

TEST_INPUT_1 = """obbvb"""
TEST_EXPECTED_1 = 16
TEST_INPUT_2 = """roygbv"""
TEST_EXPECTED_2 = 11
TEST_INPUT_3 = """vbgyor"""
TEST_EXPECTED_3 = 30
TEST_INPUT_4 = """vvvvvv"""
TEST_EXPECTED_4 = 35


def test_part1_1():
    """Test part 1."""
    assert part1(TEST_INPUT_1) == TEST_EXPECTED_1


def test_part1_2():
    """Test part 1."""
    assert part1(TEST_INPUT_2) == TEST_EXPECTED_2


def test_part1_3():
    """Test part 1."""
    assert part1(TEST_INPUT_3) == TEST_EXPECTED_3


def test_part1_4():
    """Test part 1."""
    assert part1(TEST_INPUT_4) == TEST_EXPECTED_4


TEST_INPUT_5 = """rybryb"""
TEST_EXPECTED_5 = 32
TEST_INPUT_6 = """vrvbvg"""
TEST_EXPECTED_6 = 33
TEST_INPUT_7 = """groovyyoyo"""
TEST_EXPECTED_7 = 55
TEST_INPUT_8 = """roygbvroygbvroygbv"""
TEST_EXPECTED_8 = 103


def test_part2_1():
    """Test part 2."""
    assert part2(TEST_INPUT_5) == TEST_EXPECTED_5


def test_part2_2():
    """Test part 2."""
    assert part2(TEST_INPUT_6) == TEST_EXPECTED_6


def test_part2_3():
    """Test part 2."""
    assert part2(TEST_INPUT_7) == TEST_EXPECTED_7


def test_part2_4():
    """Test part 2."""
    assert part2(TEST_INPUT_8) == TEST_EXPECTED_8
