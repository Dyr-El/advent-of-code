"""Puzzle solution entry points."""

PATTERN = "roygbvroygbv"


def travel_steps(instr: str) -> int | str:
    """Calculate the travel steps for a given program."""
    idx = 0
    for ch in instr:
        local_idx = idx % (len(PATTERN) // 2)
        offset = PATTERN.find(ch, local_idx + 1)
        if offset == -1:
            return "Invalid input"
        idx += offset - local_idx
    return idx


def part1(raw: str) -> int | str:
    """Solve part 1."""
    return travel_steps(raw)


def part2(raw: str) -> int | str:
    """Solve part 2."""
    # The longest path is the one that goes throught the colors in the reverse order of the pattern,
    # so we sort the input string by this order to get the longest path.
    prio = "rvbgyo"
    try:
        raw = "".join(sorted(raw, key=lambda x: prio.index(x)))
    except ValueError:
        return "Invalid input"
    return travel_steps(raw)
