"""Puzzle solution entry points."""


def parse_area(raw: str):
    """Parse the area from the raw input."""
    board = set()
    robots = []
    havens = []
    for lidx, line in enumerate(raw.splitlines()):
        for cidx, char in enumerate(line):
            if char in ".@S":
                board.add((lidx, cidx))
            if char == "S":
                havens.append((lidx, cidx))
            if char == "@":
                robots.append((lidx, cidx))
    return board, robots, havens


def parse_areas(raw: str):
    """Parse multiple areas from the raw input."""
    areas = []
    for area in raw.split("\n\n"):
        areas.append(parse_area(area))
    return areas


def find_shortest_path(board, start, ends):
    """Find the shortest path from start to any of the ends using BFS."""
    from collections import deque

    queue = deque([(start, 0)])  # (position, distance)
    visited = set([start])

    while queue:
        current, dist = queue.popleft()
        if current in ends:
            return dist
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            neighbor = (current[0] + dx, current[1] + dy)
            if neighbor in board and neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return float("inf")  # No path found


def part1(raw: str) -> int | str:
    areas = parse_areas(raw)
    result = 1
    for area in areas:
        total_distance = 0
        board, robots, havens = area
        if len(robots) != len(havens):
            return "Invalid input: number of robots and havens must be equal."
        for robot in robots:
            distance = find_shortest_path(board, robot, set(havens))
            if distance == float("inf"):
                return "No path found for a robot to any haven."
            total_distance += distance
        result *= total_distance
    return result


def distance_to_haven(board, haven):
    """Calculate the distance from a haven to all reachable points on the board."""
    from collections import deque

    queue = deque([(haven, 0)])  # (position, distance)
    distances = {haven: 0}

    while queue:
        current, dist = queue.popleft()
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            neighbor = (current[0] + dx, current[1] + dy)
            if neighbor in board and neighbor not in distances:
                distances[neighbor] = dist + 1
                queue.append((neighbor, dist + 1))
    return distances


def precompute_distances(board, havens):
    """Precompute distances from each haven to all reachable points on the board."""
    distance_map = {}
    for haven in havens:
        distance_map.update(distance_to_haven(board, haven))
    return distance_map


def calculate_robot_distances(board, robots, distance):
    """Calculate the total distances for all robots to a haven using precomputed distances."""
    total_distance = 0
    for robot in robots:
        if robot in distance:
            total_distance += distance[robot]
        else:
            return float("inf")  # If a robot cannot reach the haven
    return total_distance


def minimum_robot_distance(board, robots, distances):
    """Calculate the minimum distance for the furthest robot to reach a haven."""
    max_distance = 0
    for robot in robots:
        if robot in distances:
            max_distance = max(max_distance, distances[robot])
        else:
            return float("inf")  # If a robot cannot reach the haven
    return max_distance


def find_shortest_broadcast(board, starts, ends):
    """Find the shortest path from start to any of the ends using BFS."""

    import heapq

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    precomputed_moves = {}
    for pos in board:
        for direction in directions:
            dx, dy = direction
            neighbor = (pos[0] + dx, pos[1] + dy)
            precomputed_moves[(pos, direction)] = neighbor if neighbor in board else pos
    distances = precompute_distances(board, ends)
    key = tuple(starts)
    value = minimum_robot_distance(board, starts, distances) + 0
    if value == float("inf"):
        return float("inf")  # If any robot cannot reach a haven
    queue = [(value, key, 0)]
    heapq.heapify(queue)
    visited = {key: 0}
    limit = float("inf")  # Set a limit to avoid infinite loops
    while queue:
        _, current, dist = heapq.heappop(queue)
        if all(robot in ends for robot in current):
            if dist < limit:
                limit = dist
                print(f"New best distance found: {limit}")
            continue
        if dist >= limit:
            continue  # Skip if the current distance exceeds the limit
        for direction in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            next_state = tuple(
                precomputed_moves[(robot, direction)] for robot in current
            )
            value = calculate_robot_distances(board, next_state, distances) + dist + 1
            if value == float("inf"):
                continue  # If any robot cannot reach a haven
            if next_state not in visited or dist + 1 < visited[next_state]:
                if dist + minimum_robot_distance(board, next_state, distances) >= limit:
                    continue  # Skip if the estimated distance exceeds the limit
                visited[next_state] = dist + 1
                heapq.heappush(queue, (value, next_state, dist + 1))
    return limit


def part2(raw: str) -> int | str:
    areas = parse_areas(raw)
    result = 1
    for area in areas:
        board, robots, havens = area
        if len(robots) != len(havens):
            return "Invalid input: number of robots and havens must be equal."
        distance = find_shortest_broadcast(board, robots, set(havens))
        if distance == float("inf"):
            return "No path found for a robot to any haven."
        result *= distance
        print(f"Distance: {distance}, Result: {result}")
    return result
