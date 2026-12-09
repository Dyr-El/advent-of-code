"""Puzzle solution entry points."""

import sys


def parse_board(raw: str):
    """Parse the board from the raw input."""
    board = {}
    for y, line in enumerate(raw.splitlines()):
        for x, char in enumerate(line):
            board[(x, y)] = char
    return board


def print_board(board):
    """Print the board."""
    max_x = max(x for x, y in board.keys())
    max_y = max(y for x, y in board.keys())
    print("=" * (max_x + 1))
    for y in range(max_y + 1):
        line = ""
        for x in range(max_x + 1):
            line += board.get((x, y), "#")
        print(line)


def fill_in_simple(board):
    """Fill in simple connections on the board."""
    changed = True
    while changed:
        changed = False
        new_board = board.copy()
        for (x, y), c in board.items():
            if c == ".":
                connects_up = board.get((x, y - 1), "#") in ("|", "F", "7")
                blocked_up = board.get((x, y - 1), "#") in ("-", "L", "J", "#")
                connects_down = board.get((x, y + 1), "#") in ("|", "L", "J")
                blocked_down = board.get((x, y + 1), "#") in ("-", "F", "7", "#")
                connects_left = board.get((x - 1, y), "#") in ("-", "F", "L")
                blocked_left = board.get((x - 1, y), "#") in ("|", "7", "J", "#")
                connects_right = board.get((x + 1, y), "#") in ("-", "7", "J")
                blocked_right = board.get((x + 1, y), "#") in ("|", "F", "L", "#")
                if (
                    connects_up
                    and connects_down
                    and not (connects_left or connects_right)
                ):
                    changed = True
                    new_board[(x, y)] = "|"
                elif (
                    connects_left
                    and connects_right
                    and not (connects_up or connects_down)
                ):
                    changed = True
                    new_board[(x, y)] = "-"
                elif (
                    connects_up
                    and connects_right
                    and not (connects_down or connects_left)
                ):
                    changed = True
                    new_board[(x, y)] = "L"
                elif (
                    connects_up
                    and connects_left
                    and not (connects_down or connects_right)
                ):
                    changed = True
                    new_board[(x, y)] = "J"
                elif (
                    connects_down
                    and connects_right
                    and not (connects_up or connects_left)
                ):
                    changed = True
                    new_board[(x, y)] = "F"
                elif (
                    connects_down
                    and connects_left
                    and not (connects_up or connects_right)
                ):
                    changed = True
                    new_board[(x, y)] = "7"
                elif (
                    blocked_up and blocked_down and not (blocked_left or blocked_right)
                ):
                    changed = True
                    new_board[(x, y)] = "-"
                elif (
                    blocked_left and blocked_right and not (blocked_up or blocked_down)
                ):
                    changed = True
                    new_board[(x, y)] = "|"
                elif (
                    blocked_up and blocked_right and not (blocked_down or blocked_left)
                ):
                    changed = True
                    new_board[(x, y)] = "7"
                elif (
                    blocked_up and blocked_left and not (blocked_down or blocked_right)
                ):
                    changed = True
                    new_board[(x, y)] = "F"
                elif (
                    blocked_down and blocked_right and not (blocked_up or blocked_left)
                ):
                    changed = True
                    new_board[(x, y)] = "J"
                elif (
                    blocked_down and blocked_left and not (blocked_up or blocked_right)
                ):
                    changed = True
                    new_board[(x, y)] = "L"
        board = new_board
    return board


def score_board(board):
    """Score the board."""
    result = 0
    for (x, y), c in board.items():
        base = {"|": 2, "-": 3, "L": 11, "J": 13, "7": 7, "F": 5}.get(c, 0)
        result += base * (y + x * 1000 + 1)
    return result


def part1(raw: str) -> int | str:
    board = parse_board(raw)
    board = fill_in_simple(board)
    result = score_board(board)
    return result


def find_loop(board, start):
    """Find a loop in the board starting from the given position."""
    visited = set()
    stack = [start]
    while stack:
        pos = stack.pop()
        if pos in visited:
            continue
        visited.add(pos)
        x, y = pos
        c = board.get(pos, "#")
        if c == "|":
            for dy in [-1, 1]:
                neighbor = (x, y + dy)
                stack.append(neighbor)
        elif c == "-":
            for dx in [-1, 1]:
                neighbor = (x + dx, y)
                stack.append(neighbor)
        elif c == "L":
            for dx, dy in [(0, -1), (1, 0)]:
                neighbor = (x + dx, y + dy)
                stack.append(neighbor)
        elif c == "J":
            for dx, dy in [(0, -1), (-1, 0)]:
                neighbor = (x + dx, y + dy)
                stack.append(neighbor)
        elif c == "7":
            for dx, dy in [(0, 1), (-1, 0)]:
                neighbor = (x + dx, y + dy)
                stack.append(neighbor)
        elif c == "F":
            for dx, dy in [(0, 1), (1, 0)]:
                neighbor = (x + dx, y + dy)
                stack.append(neighbor)
        else:
            return 0
    return len(visited)


def check_single_loop(board):
    """Check if the board has a single loop."""
    start = next(
        (pos for pos, c in board.items() if c in {"|", "-", "L", "J", "7", "F"}), None
    )
    if not start:
        return False
    return find_loop(board, start) == sum(
        1 for c in board.values() if c in {"|", "-", "L", "J", "7", "F"}
    )


def try_out_possibilities(
    board, total_cells_to_fill=None, unresolved_cells=None, next_cell_idx=None
):
    """Try out possibilities on the board."""
    if total_cells_to_fill is None:
        total_cells_to_fill = sum(1 for c in board.values() if c != "#")
    if unresolved_cells is None:
        unresolved_cells = [pos for pos, c in board.items() if c == "."]
        next_cell_idx = 0
    if next_cell_idx >= len(unresolved_cells):
        if check_single_loop(board):
            return board
        else:
            return None
    x, y = unresolved_cells[next_cell_idx]
    connect_above = board.get((x, y - 1), "#") in {"|", "F", "7"}
    connect_below = board.get((x, y + 1), "#") in {"|", "L", "J"}
    connect_left = board.get((x - 1, y), "#") in {"-", "F", "L"}
    connect_right = board.get((x + 1, y), "#") in {"-", "7", "J"}
    if sum([connect_above, connect_below, connect_left, connect_right]) >= 3:
        return None
    blocked_above = board.get((x, y - 1), "#") in {"-", "L", "J", "#"}
    blocked_below = board.get((x, y + 1), "#") in {"-", "F", "7", "#"}
    blocked_left = board.get((x - 1, y), "#") in {"|", "7", "J", "#"}
    blocked_right = board.get((x + 1, y), "#") in {"|", "F", "L", "#"}
    if sum([blocked_above, blocked_below, blocked_left, blocked_right]) >= 3:
        return None
    for possibility in {"|", "-", "L", "J", "7", "F"}:
        if possibility in {"|", "L", "J"} and board.get((x, y - 1), "#") not in {
            "|",
            "F",
            "7",
            ".",
        }:
            continue
        if possibility in {"|", "F", "7"} and board.get((x, y + 1), "#") not in {
            "|",
            "L",
            "J",
            ".",
        }:
            continue
        if possibility in {"-", "7", "J"} and board.get((x - 1, y), "#") not in {
            "-",
            "L",
            "F",
            ".",
        }:
            continue
        if possibility in {"-", "F", "L"} and board.get((x + 1, y), "#") not in {
            "-",
            "7",
            "J",
            ".",
        }:
            continue
        if possibility in {"-", "7", "F"} and board.get((x, y - 1), "#") in {
            "|",
            "F",
            "7",
        }:
            continue
        if possibility in {"-", "J", "L"} and board.get((x, y + 1), "#") in {
            "|",
            "L",
            "J",
        }:
            continue
        if possibility in {"|", "L", "F"} and board.get((x - 1, y), "#") in {
            "-",
            "F",
            "L",
        }:
            continue
        if possibility in {"|", "7", "J"} and board.get((x + 1, y), "#") in {
            "-",
            "J",
            "7",
        }:
            continue
        board[(x, y)] = possibility
        no_cells_in_loop = find_loop(board, (x, y))
        if no_cells_in_loop == total_cells_to_fill:
            return board
        elif no_cells_in_loop > 0:
            board[(x, y)] = "."
            continue
        new_board = try_out_possibilities(
            board, total_cells_to_fill, unresolved_cells, next_cell_idx + 1
        )
        if new_board is not None:
            return new_board
        board[(x, y)] = "."
    return None


def part2(raw: str) -> int | str:
    sys.setrecursionlimit(10**6)
    board = parse_board(raw)
    board = fill_in_simple(board)
    board = try_out_possibilities(board)
    result = score_board(board)
    return result
