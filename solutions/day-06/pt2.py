import logging
import operator
from collections.abc import Iterator
from itertools import cycle

_log = logging.getLogger(__name__)


def parse_input(input_text: str) -> dict[int, set[int]]:
    """Parse the input text into a dictionary of connections.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        A dictionary where the keys are integers representing nodes and the values are
        sets of integers representing connected nodes.
    """
    connections: dict[int, set[int]] = {}
    for line in input_text.strip().splitlines():
        if not line.strip():
            continue
        parts = line.split("-")
        origin = int(parts[0])
        destinations = set(map(int, parts[1].split(",")))
        if origin not in connections:
            connections[origin] = set()
        connections[origin].update(destinations)
        for dest in destinations:
            if dest not in connections:
                connections[dest] = set()
            connections[dest].add(origin)

    return connections


def remove_nodes(connections: dict[int, set[int]], to_remove: set[int]) -> None:
    """Remove nodes from the connections dictionary.

    Args:
        connections: A dictionary of connections to prune.
        to_remove: A set of nodes to remove from the connections.

    Examples:
        >>> connections = {1: {2, 3}, 2: {1}, 3: {1}}
        >>> remove_nodes(connections, {2})
        >>> connections
        {1: {3}, 3: {1}}
    """
    for node in to_remove:
        if node in connections:
            connections.pop(node)
    for neighbors in connections.values():
        neighbors.difference_update(to_remove)


def change_direction() -> Iterator[tuple[int, int]]:
    """Change direction in the connections graph.

    Yields:
        A tuple representing the change in row and column direction.
    """
    yield from cycle([(0, 1), (1, 0), (0, -1), (-1, 0)])


def find_perimeter(connections: dict[int, set[int]], start: int) -> dict[int, tuple[int, int]]:
    """Find the perimeter of the connections graph starting from a given node.

    Args:
        connections: A dictionary of connections.
        start: The starting node ID.

    Returns:
        A dictionary mapping node IDs to their (row, column) coordinates along the perimeter.

    Examples:
        >>> connections = {1: {2, 4}, 2: {1, 3, 5}, 3: {2, 6}, 4: {1, 5, 7}, 5: {2, 4, 6, 8}, 6: {3, 5, 9}, 7: {4, 8}, 8: {5, 7, 9}, 9: {6, 8}}
        >>> find_perimeter(connections, 1)
        {1: (0, 0), 2: (0, 1), 3: (0, 2), 6: (1, 2), 9: (2, 2), 8: (2, 1), 7: (2, 0), 4: (1, 0)}
    """
    directions = change_direction()
    dir = next(directions)

    perimeter = {start: (0, 0)}
    current = start
    row, col = 0, 0
    while True:
        perimeter[current] = (row, col)
        next_node = next((n for n in connections[current] if n not in perimeter and len(connections[n]) == 3), None)
        row, col = tuple(map(operator.add, (row, col), dir))
        if next_node is None:
            next_node = next(
                (n for n in connections[current] if n not in perimeter and len(connections[n]) == 2), None
            )
            if next_node is None:
                break

            dir = next(directions)

        current = next_node

    return perimeter


def construct_grid(connections: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    """Construct a grid representation of the connections.

    Args:
        connections: A dictionary of connections.

    Returns:
        A dictionary mapping node IDs to their (row, column) coordinates.

    Raises:
        ValueError: If no starting node with exactly two connections can be found.

    Examples:
        >>> connections = {1: {2, 4}, 2: {1, 3, 5}, 3: {2, 6}, 4: {1, 5, 7}, 5: {2, 4, 6, 8}, 6: {3, 5, 9}, 7: {4, 8}, 8: {5, 7, 9}, 9: {6, 8}}
        >>> construct_grid(connections)
        {1: (0, 0), 2: (0, 1), 3: (0, 2), 6: (1, 2), 9: (2, 2), 8: (2, 1), 7: (2, 0), 4: (1, 0), 5: (1, 1)}
    """
    start = next((n for n in connections if len(connections[n]) == 2), None)
    if start is None:
        raise ValueError("No starting node with exactly two connections found.")

    grid = find_perimeter(connections, start)

    while len(grid) < len(connections):
        for node in (n for n in connections if n not in grid and len(connections[n] - set(grid.keys())) == 2):
            neighbors_in_grid = {n for n in connections[node] & set(grid.keys())}
            neighbour_coords = [grid[n] for n in neighbors_in_grid]

            if (neighbour_coords[0][0], neighbour_coords[1][1]) not in grid.values():
                new_coord = (neighbour_coords[0][0], neighbour_coords[1][1])
            else:
                new_coord = (neighbour_coords[1][0], neighbour_coords[0][1])

            grid[node] = new_coord

        for node in (n for n in connections if n not in grid and len(connections[n] - set(grid.keys())) == 1):
            neighbor_in_grid = next(iter(connections[node] & set(grid.keys())))
            neighbor_coord = grid[neighbor_in_grid]

            if neighbor_coord[0] + 1 < max(c[0] for c in grid.values()):
                new_coord = (neighbor_coord[0] + 1, neighbor_coord[1])
            elif neighbor_coord[0] - 1 >= 0:
                new_coord = (neighbor_coord[0] - 1, neighbor_coord[1])
            elif neighbor_coord[1] + 1 < max(c[1] for c in grid.values()):
                new_coord = (neighbor_coord[0], neighbor_coord[1] + 1)
            else:
                new_coord = (neighbor_coord[0], neighbor_coord[1] - 1)

            grid[node] = new_coord

        for node in (n for n in connections if n not in grid and len(connections[n] - set(grid.keys())) == 0):
            neighbor_in_grid = next(iter(connections[node] & set(grid.keys())))
            neighbor_coord = grid[neighbor_in_grid]

            if neighbor_coord[0] + 1 < max(c[0] for c in grid.values()):
                new_coord = (neighbor_coord[0] + 1, neighbor_coord[1])
            elif neighbor_coord[0] - 1 >= 0:
                new_coord = (neighbor_coord[0] - 1, neighbor_coord[1])
            elif neighbor_coord[1] + 1 < max(c[1] for c in grid.values()):
                new_coord = (neighbor_coord[0], neighbor_coord[1] + 1)
            else:
                new_coord = (neighbor_coord[0], neighbor_coord[1] - 1)

            grid[node] = new_coord

    return grid


def shift_grid(grid: dict[int, tuple[int, int]], shift: tuple[int, int]) -> dict[int, tuple[int, int]]:
    """Shift the grid coordinates by a given amount.

    Args:
        grid: A dictionary mapping node IDs to their (row, column) coordinates.
        shift: A tuple representing the (row_shift, col_shift) to apply.

    Returns:
        A new dictionary with shifted coordinates.

    Examples:
        >>> grid = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        >>> shift_grid(grid, (1, -2))
        {1: (12, 18), 2: (11, 20), 3: (13, 18)}
    """
    row_shift, col_shift = shift
    return {node: (coord[0] + row_shift, coord[1] + col_shift) for node, coord in grid.items()}


def invert_grid(grid: dict[int, tuple[int, int]]) -> dict[int, tuple[int, int]]:
    """Invert the grid coordinates.

    Args:
        grid: A dictionary mapping node IDs to their (row, column) coordinates.

    Returns:
        A new dictionary with inverted coordinates.

    Examples:
        >>> grid = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        >>> invert_grid(grid)
        {1: (20, 11), 2: (22, 10), 3: (20, 12)}
    """
    return {node: (coord[1], coord[0]) for node, coord in grid.items()}


def validate_grid(
    grid: dict[int, tuple[int, int]], coord_1: tuple[int, int], coord_2: tuple[int, int], coord_3: tuple[int, int]
) -> bool:
    """Validate if the grid aligns with the given coordinates for nodes 1, 2, and 3.

    Args:
        grid: A dictionary mapping node IDs to their (row, column) coordinates.
        coord_1: The expected coordinates for node 1.
        coord_2: The expected coordinates for node 2.
        coord_3: The expected coordinates for node 3.

    Returns:
        True if the grid aligns with the given coordinates, False otherwise.

    Examples:
        >>> grid = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        >>> validate_grid(grid, (11, 20), (10, 22), (12, 20))
        True
        >>> validate_grid(grid, (0, 0), (0, 0), (0, 0))
        False
    """
    return grid.get(1) == coord_1 and grid.get(2) == coord_2 and grid.get(3) == coord_3


def solve(
    input_text: str,
    target_id: int = 2026,
    coord_1: tuple[int, int] = (47, 30),
    coord_2: tuple[int, int] = (29, 59),
    coord_3: tuple[int, int] = (56, 35),
) -> int | str:
    """Solve day-06 part 2.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.
        ValueError: If no valid grid configuration can be found that aligns with the given coordinates.

    Examples:
        >>> solve("7-8\\n6-9,8\\n1-4,6\\n5-7,6,2\\n9-2,4\\n3-1\\n8-3", 7, (11, 20), (10, 22), (12, 20))
        '12,22'
    """
    connections = parse_input(input_text)
    _log.info("Parsed %d nodes from input", len(connections))
    grid = construct_grid(connections)
    _log.info("Constructed grid with %d nodes", len(grid))

    for flipped in (False, True):
        oriented_grid = invert_grid(grid) if flipped else grid
        for rotation in range(4):
            if rotation:
                oriented_grid = {node: (coord[1], -coord[0]) for node, coord in oriented_grid.items()}

            _log.debug(
                "Trying %s grid rotated %d degrees",
                "flipped" if flipped else "original",
                rotation * 90,
            )
            delta = tuple(map(operator.sub, coord_1, oriented_grid.get(1, (0, 0))))
            assert len(delta) == 2, "Delta should be a tuple of length 2"
            candidate_grid = shift_grid(oriented_grid, delta)
            if validate_grid(candidate_grid, coord_1, coord_2, coord_3):
                _log.info("Found valid grid orientation (flipped=%s, rotation=%d degrees)", flipped, rotation * 90)
                if target_id not in candidate_grid:
                    _log.warning("Target node %d is missing; returning default coordinates (0, 0)", target_id)
                target_coord = candidate_grid.get(target_id, (0, 0))
                return f"{target_coord[0]},{target_coord[1]}"

    raise ValueError("No valid grid configuration found that aligns with the given coordinates.")
