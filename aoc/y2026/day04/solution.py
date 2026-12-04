"""Puzzle solution entry points."""


def minimum_period(line: str) -> int:
    """Return the minimum period of a line."""
    for period in range(1, len(line) + 1):
        failed = False
        pattern = ["?"] * period
        for idx, ch in enumerate(line):
            if ch == "?":
                continue
            if pattern[idx % period] == "?":
                pattern[idx % period] = ch
            elif pattern[idx % period] != ch:
                failed = True
                break
        if not failed:
            return period
    return len(line)


def part1(raw: str) -> int | str:
    return sum(minimum_period(line) for line in raw.splitlines())


def part2(raw: str) -> int | str:
    return minimum_period("".join(raw.splitlines()))
