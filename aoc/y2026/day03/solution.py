"""Puzzle solution entry points."""


def parse_input(raw: str) -> set[tuple[int, int]]:
    """Parse the input into a set of coordinates."""
    board = set()
    for lidx, line in enumerate(raw.splitlines()):
        for cidx, char in enumerate(line):
            if char not in "#.":
                raise ValueError(f"Invalid character: {char}")
            if char == "#":
                board.add((lidx, cidx))
    return board


def part1(raw: str) -> int | str:
    board = parse_input(raw)
    lmax = max(lidx for lidx, _ in board)
    result = 0
    for lidx, cidx in board:
        for lidx2 in range(lidx + 1, lmax + 1):
            if (lidx2, cidx) not in board:
                continue
            size = lidx2 - lidx
            if (lidx, cidx + size) in board and (lidx2, cidx + size) in board:
                result += 1
    return result


def part2(raw: str) -> int | str:
    board = parse_input(raw)
    result = 0
    for lidx, cidx in board:
        for lidx2, cidx2 in board:
            if lidx2 < lidx or cidx2 <= cidx:
                continue
            dl = lidx2 - lidx
            dc = cidx2 - cidx
            if (lidx + dc, cidx - dl) in board and (lidx2 + dc, cidx2 - dl) in board:
                result += 1
    return result
