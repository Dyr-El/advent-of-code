"""Puzzle solution entry points."""

from math import ceil, sqrt


def parse_input(raw: str) -> list[str]:
    """Parse the raw input into a more useful format."""
    seed, start, length = (line.split(": ")[1] for line in raw.splitlines())
    return seed, int(start), int(length)


def part1(raw: str) -> int | str:
    seed, start, length = parse_input(raw)
    count = 1
    password = seed
    while len(password) < start + length:
        password = password + "".join(reversed(password[count - 1 : count - 1 + count]))
        count += 1
    return password[start - 1 : start + length - 1]


def reverse_index(idx: int, seed_length: int):
    if idx < seed_length:
        return idx
    # After the first n steps the length of the string is:
    # seed_length + 1 + 2 + ... + n = seed_length + n(n + 1) / 2
    # We want to find the largest n such that
    # seed_length + n(n + 1) / 2 <= idx
    count_estimate = ceil(-1 / 2 + sqrt(1 / 4 - 2 * seed_length + 2 * (idx + 1)))
    last_count = count_estimate - 1
    last_length = (last_count * (last_count + 1)) // 2 + seed_length
    idx_into_new_letters = idx - last_length
    last_step_start = last_count
    last_step_end = last_step_start + count_estimate
    last_idx = last_step_end - idx_into_new_letters - 1
    return reverse_index(last_idx, seed_length)


def part2(raw: str) -> int | str:
    seed, start, length = parse_input(raw)
    start += 100000000000000
    s = ""
    for i in range(start - 1, start + length - 1):
        idx = reverse_index(i, len(seed))
        s += seed[idx]
    return s
