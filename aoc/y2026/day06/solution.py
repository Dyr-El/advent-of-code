"""Puzzle solution entry points."""


def parse_input(raw: str) -> list[tuple[str, list[str]]]:
    """Parse the input inte a graph representation."""
    grid = {}
    for line in raw.splitlines():
        start, _, lights = line.partition("-")
        lights = lights.split(",")
        if start not in grid:
            grid[start] = set()
        for light in lights:
            if light not in grid:
                grid[light] = set()
            grid[start].add(light)
            grid[light].add(start)
    return grid


def distance(grid: dict[str, set[str]], start: str, end: str) -> int:
    """Calculate the distance between two lights in the grid."""
    visited = set()
    queue = [(start, 0)]
    while queue:
        current, dist = queue.pop(0)
        if current == end:
            return dist
        visited.add(current)
        for neighbor in grid[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return -1


def distances(grid: dict[str, set[str]], start: str) -> dict[str, int]:
    """Calculate the distance between the start light and all other lights in the grid."""
    visited = set()
    queue = [(start, 0)]
    dists = {}
    while queue:
        current, dist = queue.pop(0)
        dists[current] = dist
        visited.add(current)
        for neighbor in grid[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return dists


def find_all_at_distance(
    grid: dict[str, set[str]], start: str, distance: int
) -> set[str]:
    """Find all lights at a given distance from the start light."""
    visited = set()
    queue = [(start, 0)]
    result = set()
    while queue:
        current, dist = queue.pop(0)
        if dist == distance:
            result.add(current)
        elif dist < distance:
            visited.add(current)
            for neighbor in grid[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))
    return result


def find_corners(grid: dict[str, set[str]]) -> set[str]:
    """Find all corners in the grid."""
    corners = set()
    for light in grid:
        if len(grid[light]) == 2:
            corners.add(light)
    return corners


def mirror_coords(coords: dict[str, tuple[int, int]]) -> dict[str, tuple[int, int]]:
    """Mirror the coordinates of the lights."""
    return {light: (y, x) for light, (x, y) in coords.items()}


def rotate_coords(coords: dict[str, tuple[int, int]]) -> dict[str, tuple[int, int]]:
    """Rotate the coordinates of the lights 90 degrees clockwise."""
    max_x = max(c[0] for c in coords.values())
    rotated = {}
    for light, (x, y) in coords.items():
        rotated[light] = (y, max_x - x)
    return rotated


def offset_coords(
    coords: dict[str, tuple[int, int]], offset: tuple[int, int], offset_id: str
) -> None:
    """Offset the coordinates of the lights."""
    delta = (coords[offset_id][0] - offset[0], coords[offset_id][1] - offset[1])
    for light in coords:
        x, y = coords[light]
        coords[light] = (x - delta[0], y - delta[1])


def create_all_variants(
    coords: dict[str, tuple[int, int]],
) -> list[dict[str, tuple[int, int]]]:
    """Create all variants of the coordinates."""
    variants = [coords, mirror_coords(coords)]
    for _ in range(3):
        variants.append(rotate_coords(variants[-2]))
        variants.append(rotate_coords(variants[-2]))
    return variants


def part1(raw: str) -> int | str:
    grid = parse_input(raw)
    corners = find_corners(grid)
    start_corner = corners.pop()
    corners_dist = [
        (distance(grid, start_corner, corner), corner) for corner in corners
    ]
    corners_dist.sort()
    adjacent_corner_dist, adjacent_corner = corners_dist.pop(0)
    middle_light = find_all_at_distance(
        grid, start_corner, adjacent_corner_dist
    ) & find_all_at_distance(grid, adjacent_corner, adjacent_corner_dist)
    if middle_light:
        return middle_light.pop()
    return "Not found"


def part2(raw: str) -> int | str:
    grid = parse_input(raw)
    corners = find_corners(grid)
    start_corner = corners.pop()
    corners_dist = [
        (distance(grid, start_corner, corner), corner) for corner in corners
    ]
    corners_dist.sort()
    adjacent_corner_dist, adjacent_corner = corners_dist.pop(0)
    start_corner_distances = distances(grid, start_corner)
    adjacent_corner_distances = distances(grid, adjacent_corner)
    coords = {}
    # Different coordinates for the test and the real input.
    if len(grid) < 10:
        interesting_coords = ("1", "2", "3", "7")
    else:
        interesting_coords = ("1", "2", "3", "2026")
    for light in interesting_coords:
        x = (
            start_corner_distances[light]
            - adjacent_corner_distances[light]
            + adjacent_corner_dist
        )
        y = (
            adjacent_corner_distances[light]
            + start_corner_distances[light]
            - adjacent_corner_dist
        )
        coords[light] = (x // 2, y // 2)
    coord_variants = create_all_variants(coords)
    offset_id = "1"
    # Different offsets for the test input and the real input, since the test input is smaller and has different coordinates.
    if len(grid) < 10:
        offset = (11, 20)
        checks = {"2": (10, 22), "3": (12, 20)}
        goal = "7"
    else:
        offset = (47, 30)
        checks = {"2": (29, 59), "3": (56, 35)}
        goal = "2026"
    for coord_set in coord_variants:
        offset_coords(coord_set, offset, offset_id)
        if all(
            coord_set[check] == check_coord for check, check_coord in checks.items()
        ):
            return f"{coord_set[goal][0]},{coord_set[goal][1]}"
    return "Not Found"
