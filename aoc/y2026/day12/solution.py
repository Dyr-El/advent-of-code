"""Puzzle solution entry points."""

from collections import deque


class Board:
    def __init__(self, name: str, other_boards):
        self._name = name
        self._other_boards = other_boards
        self._minx = 0
        self._maxx = -1
        self._miny = 0
        self._maxy = -1

    def register(self):
        raise NotImplementedError()

    def entrances(self) -> set[tuple[int, int]]:
        raise NotImplementedError()

    def precalculate(self):
        raise NotImplementedError()

    def cost(self, start, end):
        raise NotImplementedError()

    @property
    def other_boards(self):
        return self._other_boards

    @property
    def name(self):
        return self._name

    @property
    def minx(self) -> int:
        return self._minx

    @property
    def maxx(self) -> int:
        return self._maxx

    @property
    def miny(self) -> int:
        return self._miny

    @property
    def maxy(self) -> int:
        return self._maxy

    @property
    def size(self) -> int:
        return self._maxx - self._minx + 1


class Mundane(Board):
    def parse(self, raw: str):
        self._board = set()
        for lidx, line in enumerate(raw.splitlines()):
            for cidx, c in enumerate(line):
                if c == ".":
                    self._board.add((cidx, lidx))

    def precalculate(self):
        self._costs = dict()
        for start in self._entrances:
            self._costs[start] = {start: 0}
            remaining = deque([start])
            while remaining:
                pos = remaining.popleft()
                for neighbor in [
                    (pos[0] + 1, pos[1]),
                    (pos[0] - 1, pos[1]),
                    (pos[0], pos[1] + 1),
                    (pos[0], pos[1] - 1),
                ]:
                    if neighbor in self._board and neighbor not in self._costs[start]:
                        self._costs[start][neighbor] = self._costs[start][pos] + 1
                        remaining.append(neighbor)
            self._costs[start] = {
                end: value
                for end, value in self._costs[start].items()
                if end in self._entrances
            }
        dead_ends = set()
        for start in self._entrances:
            if start not in self._costs or len(self._costs[start]) == 1:
                dead_ends.add(start)
        for pos in dead_ends:
            self._entrances.discard(pos)

    def register(self):
        self.other_boards[("mundane", self._name)] = self

    def __init__(self, name: str, raw: str, other_boards):
        super().__init__(name, other_boards)
        self.parse(raw)
        self._minx = min(pos[0] for pos in self._board)
        self._maxx = max(pos[0] for pos in self._board)
        self._miny = min(pos[1] for pos in self._board)
        self._maxy = max(pos[1] for pos in self._board)
        self._entrances = {
            pos
            for pos in self._board
            if pos[0] in (self._minx, self._maxx) or pos[1] in (self._miny, self._maxy)
        }
        self.register()
        self.precalculate()

    def entrances(self) -> set[tuple[int, int]]:
        return self._entrances

    def cost(self, start, end):
        if start in self._costs and end in self._costs[start]:
            return self._costs[start][end]
        else:
            return None


class Recursive(Board):
    def parse(self, raw: str):
        self._board = dict()
        for lidx, line in enumerate(raw.splitlines()):
            for cidx, c in enumerate(line):
                self._board[(cidx, lidx)] = c

    def __init__(self, name: str, raw: str, level: int, other_boards):
        super().__init__(name, other_boards)
        self._name = name
        self._level = level
        self.parse(raw)
        self._minx = min(pos[0] for pos in self._board)
        self._maxx = max(pos[0] for pos in self._board)
        self._miny = min(pos[1] for pos in self._board)
        self._maxy = max(pos[1] for pos in self._board)
        self._size = self._maxx - self._minx + 1
        self._cell_size = self.size**self.level
        self._rec_size = self.size * self.cell_size
        self.register()

    def register(self):
        self.other_boards[("recursive", self._name, self._level)] = self

    @property
    def level(self):
        return self._level

    @property
    def cell_size(self):
        return self._cell_size

    @property
    def rec_size(self):
        return self._rec_size

    def precalculate(self):
        self._entrances = set()
        if self._level == 0:
            mundane = self.other_boards[("mundane", self.name)]
            self._entrances = mundane.entrances()
            self._costs = {
                start: {
                    end: mundane.cost(start, end)
                    for end in self._entrances
                    if mundane.cost(start, end) is not None
                }
                for start in self._entrances
            }
            return
        self._entrances = set()
        for pos, c in self._board.items():
            if pos[0] in (self.minx, self.maxx) or pos[1] in (self.miny, self.maxy):
                for sub_pos in self.other_boards[
                    ("recursive", c, self._level - 1)
                ].entrances():
                    the_pos = (
                        pos[0] * self.cell_size + sub_pos[0],
                        pos[1] * self.cell_size + sub_pos[1],
                    )
                    if the_pos[0] in (0, self.rec_size - 1) or the_pos[1] in (
                        0,
                        self.rec_size - 1,
                    ):
                        self._entrances.add(the_pos)
        self._costs = {}
        for start in self._entrances:
            self._costs[start] = {start: 0}
            remaining = deque([start])
            while remaining:
                pos = remaining.popleft()
                sub_pos = (pos[0] // self.cell_size, pos[1] // self.cell_size)
                sub_board = self.other_boards[
                    ("recursive", self._board[sub_pos], self._level - 1)
                ]
                sub_board_pos = (pos[0] % self.cell_size, pos[1] % self.cell_size)
                for end in sub_board.entrances():
                    c = sub_board.cost(sub_board_pos, end)
                    if c is None or c == 0:
                        continue
                    c += self._costs[start][pos]
                    the_end = (
                        sub_pos[0] * self.cell_size + end[0],
                        sub_pos[1] * self.cell_size + end[1],
                    )
                    if the_end in self._entrances and c < self._costs[start].get(
                        the_end, float("inf")
                    ):
                        self._costs[start][the_end] = c
                        continue
                    for neighbour in (
                        (the_end[0] + dx, the_end[1] + dy)
                        for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0))
                    ):
                        neighbour_sub_pos = (
                            neighbour[0] // self.cell_size,
                            neighbour[1] // self.cell_size,
                        )
                        if neighbour_sub_pos not in self._board:
                            continue
                        neighbour_sub_board = self.other_boards[
                            (
                                "recursive",
                                self._board[neighbour_sub_pos],
                                self._level - 1,
                            )
                        ]
                        neighbour_sub_board_pos = (
                            neighbour[0] % self.cell_size,
                            neighbour[1] % self.cell_size,
                        )
                        if (
                            neighbour_sub_board_pos
                            not in neighbour_sub_board.entrances()
                        ):
                            continue
                        if (
                            neighbour not in self._costs[start]
                            or self._costs[start][neighbour] > c + 1
                        ):
                            self._costs[start][neighbour] = c + 1
                            remaining.append(neighbour)
            self._costs[start] = {
                end: value
                for end, value in self._costs[start].items()
                if end in self._entrances
            }
        dead_ends = set()
        for start in self._entrances:
            if start not in self._costs or len(self._costs[start]) == 1:
                dead_ends.add(start)
        for pos in dead_ends:
            self._entrances.discard(pos)

    def entrances(self) -> set[tuple[int, int]]:
        if not hasattr(self, "_entrances"):
            self.precalculate()
        return self._entrances

    def cost(self, start: tuple[int, int], end: tuple[int, int]) -> int | None:
        if not hasattr(self, "_costs"):
            self.precalculate()
        return self._costs.get(start, {}).get(end, None)

    def find_shortest_way(
        self, start_pos: tuple[int, int]
    ) -> dict[tuple[int, int], int] | None:
        if not hasattr(self, "_costs"):
            self.precalculate()
        return self._costs.get(start_pos, None)


def parse(raw: str, levels: int) -> dict:
    boards = {}
    for rooms_def in raw.split("\n\n\n"):
        room_name_line, rec_room, mun_room = rooms_def.split("\n\n")
        room_name = room_name_line.split('"')[1]
        _ = Mundane(room_name, mun_room, boards)
        for level in range(levels + 1):
            _ = Recursive(room_name, rec_room, level, boards)
    return boards


def part1(raw: str) -> int | str:
    levels = 9
    boards = parse(raw, levels)
    result = None
    for start_pos in boards[("recursive", "T", levels)].entrances():
        if start_pos[0] != 0:
            continue
        end_costs = boards[("recursive", "T", levels)].find_shortest_way(start_pos)
        for end_pos, cost in (end_costs or {}).items():
            if end_pos not in boards[("recursive", "T", levels)].entrances():
                continue
            if (
                end_pos[0]
                != boards[("recursive", "T", levels)]._size ** (levels + 1) - 1
            ):
                continue
            result = cost
    return str(result)


def part2(raw: str) -> int | str:
    return "No part 2 for last day's puzzle"
