"""Puzzle solution entry points."""

from collections import deque


class Mundane:
    def parse(self, raw: str):
        self._board = set()
        for lidx, line in enumerate(raw.splitlines()):
            for cidx, c in enumerate(line):
                if c == ".":
                    self._board.add((cidx, lidx))

    def precalculate(self):
        self._costs = dict()
        for start in self._doors:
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

    def __init__(self, raw: str):
        self.parse(raw)
        self._minx = min(pos[0] for pos in self._board)
        self._maxx = max(pos[0] for pos in self._board)
        self._miny = min(pos[1] for pos in self._board)
        self._maxy = max(pos[1] for pos in self._board)
        self._doors = {
            pos
            for pos in self._board
            if pos[0] in (self._minx, self._maxx) or pos[1] in (self._miny, self._maxy)
        }
        self.precalculate()

    def entrances(self) -> set[tuple[int, int]]:
        return self._doors

    def cost(self, start, end):
        if start in self._costs and end in self._costs[start]:
            return self._costs[start][end]
        else:
            return None


class Recursive:
    def parse(self, raw: str):
        self._board = dict()
        for lidx, line in enumerate(raw.splitlines()):
            for cidx, c in enumerate(line):
                self._board[(cidx, lidx)] = c

    def set_mundanes(self, mundanes: dict[str, Mundane]):
        self._mundanes = mundanes

    def set_recursives(self, recursives: dict[str, "Recursive"]):
        self._recursives = recursives

    def __init__(self, raw: str):
        self.parse(raw)
        self._minx = min(pos[0] for pos in self._board)
        self._maxx = max(pos[0] for pos in self._board)
        self._miny = min(pos[1] for pos in self._board)
        self._maxy = max(pos[1] for pos in self._board)
        self._size = self._maxx - self._minx + 1
        self._entrances = {}
        self._costs = {}

    def precalculate(self, level: int):
        if level in self._costs:
            return
        self._costs[level] = dict()
        for pos, c in self._board.items():
            if pos[0] not in (self._minx, self._maxx) and pos[1] not in (
                self._miny,
                self._maxy,
            ):
                continue
            if level == 1:
                for pos2 in self._mundanes[c].entrances():
                    total_pos = (
                        pos2[0] + pos[0] * self._size**level,
                        pos2[1] + pos[1] * self._size**level,
                    )
                    self._entrances[level].add(total_pos)
            else:
                if not self._recursives[c].entrances(level - 1):
                    self._recursives[c].find_entrances(level - 1)
                for pos2 in self._recursives[c].entrances(level - 1):
                    total_pos = (
                        pos2[0] + pos[0] * self._size**level,
                        pos2[1] + pos[1] * self._size**level,
                    )
                    self._entrances[level].add(total_pos)

    def entrances(self, level: int) -> set[tuple[int, int]]:
        if level in self._entrances:
            for pos in self._entrances[level]:
                yield pos
        else:
            self._entrances[level] = set()
            min_x, max_x = 0, self._size ** (level + 1) - 1
            min_y, max_y = 0, self._size ** (level + 1) - 1
            # Left side
            for y in range(self._miny, self._maxy + 1):
                pos = (self._minx, y)
                c = self._board[pos]
                if level == 1:
                    for pos2 in self._mundanes[c].entrances():
                        total_pos = (
                            pos2[0] + pos[0] * self._size**level,
                            pos2[1] + pos[1] * self._size**level,
                        )
                        if total_pos[0] != min_x:
                            continue
                        self._entrances[level].add(total_pos)
                        yield total_pos
                else:
                    for pos2 in self._recursives[c].entrances(level - 1):
                        total_pos = (
                            pos2[0] + pos[0] * self._size**level,
                            pos2[1] + pos[1] * self._size**level,
                        )
                        if total_pos[0] != min_x:
                            continue
                        self._entrances[level].add(total_pos)
                        yield total_pos
            # Upper side
            for x in range(self._minx, self._maxx + 1):
                pos = (x, self._miny)
                c = self._board[pos]
                if level == 1:
                    for pos2 in self._mundanes[c].entrances():
                        total_pos = (
                            pos2[0] + pos[0] * self._size**level,
                            pos2[1] + pos[1] * self._size**level,
                        )
                        if total_pos[1] != min_y:
                            continue
                        self._entrances[level].add(total_pos)
                        yield total_pos
                else:
                    for pos2 in self._recursives[c].entrances(level - 1):
                        total_pos = (
                            pos2[0] + pos[0] * self._size**level,
                            pos2[1] + pos[1] * self._size**level,
                        )
                        if total_pos[1] != min_y:
                            continue
                        self._entrances[level].add(total_pos)
                        yield total_pos
            # Right side
            for y in range(self._miny, self._maxy + 1):
                pos = (self._maxx, y)
                c = self._board[pos]
                if level == 1:
                    for pos2 in self._mundanes[c].entrances():
                        total_pos = (
                            pos2[0] + pos[0] * self._size**level,
                            pos2[1] + pos[1] * self._size**level,
                        )
                        if total_pos[0] != max_x:
                            continue
                        self._entrances[level].add(total_pos)
                        yield total_pos
                else:
                    for pos2 in self._recursives[c].entrances(level - 1):
                        total_pos = (
                            pos2[0] + pos[0] * self._size**level,
                            pos2[1] + pos[1] * self._size**level,
                        )
                        if total_pos[0] != max_x:
                            continue
                        self._entrances[level].add(total_pos)
                        yield total_pos
            # Lower side
            for pos, c in self._board.items():
                if pos[0] not in (self._minx, self._maxx) and pos[1] not in (
                    self._miny,
                    self._maxy,
                ):
                    continue
                if level == 1:
                    for pos2 in self._mundanes[c].entrances():
                        total_pos = (
                            pos2[0] + pos[0] * self._size**level,
                            pos2[1] + pos[1] * self._size**level,
                        )
                        if total_pos[0] not in (min_x, max_x) and total_pos[1] not in (
                            min_y,
                            max_y,
                        ):
                            continue
                        self._entrances[level].add(total_pos)
                        yield total_pos
                else:
                    if not self._recursives[c].entrances(level - 1):
                        self._recursives[c].find_entrances(level - 1)
                    for pos2 in self._recursives[c].entrances(level - 1):
                        total_pos = (
                            pos2[0] + pos[0] * self._size**level,
                            pos2[1] + pos[1] * self._size**level,
                        )
                        if total_pos[0] not in (min_x, max_x) and total_pos[1] not in (
                            min_y,
                            max_y,
                        ):
                            continue
                        self._entrances[level].add(total_pos)
                        yield total_pos

    def find_shortest_way(
        self, level: int, start_pos: tuple[int, int], max_x: int
    ) -> int:
        if start_pos[0] == max_x:
            return 0
        if level == 0:
            for end_pos in self.entrances(level):
                if end_pos[0] == max_x:
                    cost = self.cost(start_pos, end_pos)
                    if cost is not None:
                        return cost
            return None
        remaining = deque([(start_pos, 0)])
        costs = {start_pos: 0}
        visited = {start_pos}


def parse(raw: str) -> dict[tuple[dict, dict]]:
    mundane, recursive = {}, {}
    for rooms_def in raw.split("\n\n\n"):
        room_name_line, rec_room, mun_room = rooms_def.split("\n\n")
        room_name = room_name_line.split('"')[1]
        recursive[room_name] = Recursive(rec_room)
        mundane[room_name] = Mundane(mun_room)
    return mundane, recursive


def part1(raw: str) -> int | str:
    mundane, recursive = parse(raw)
    for recursive_room in recursive.values():
        recursive_room.set_mundanes(mundane)
        recursive_room.set_recursives(recursive)
    levl = 8
    start_pos = {pos for pos in recursive["T"].entrances(levl) if pos[0] == 0}
    print(len(start_pos))
    max_x = max(pos[0] for pos in recursive["T"].entrances(levl))
    result = recursive["T"].find_shortest_way(levl, start_pos, max_x)
    raise NotImplementedError


def part2(raw: str) -> int | str:
    raise NotImplementedError
