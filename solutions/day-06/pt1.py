import logging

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


def prune_connections(connections: dict[int, set[int]], to_remove: set[int]) -> None:
    """Remove nodes from the connections dictionary.

    Args:
        connections: A dictionary of connections to prune.
        to_remove: A set of nodes to remove from the connections.

    Examples:
        >>> connections = {1: {2, 3}, 2: {1}, 3: {1}}
        >>> prune_connections(connections, {2})
        >>> connections
        {1: {3}, 3: {1}}
    """
    for node in to_remove:
        if node in connections:
            connections.pop(node)
    for neighbors in connections.values():
        neighbors.difference_update(to_remove)


def solve(input_text: str) -> int | str:
    """Solve day-06 part 1.

    Args:
        input_text: The puzzle input as a string.

    Returns:
        The solution as an integer or string.

    Raises:
        NotImplementedError: If the solution is not implemented.

    Examples:
        >>> solve("7-8\\n6-9,8\\n1-4,6\\n5-7,6,2\\n9-2,4\\n3-1\\n8-3")
        6
    """
    connections = parse_input(input_text)
    _log.debug("Parsed connections: %s", connections)

    while len(connections) > 1:
        to_remove = set()
        for node, neighbors in list(connections.items()):
            if len(neighbors) < 4:
                to_remove.add(node)

        _log.debug("Removing: %s", to_remove)
        prune_connections(connections, to_remove)

    return connections.popitem()[0] if connections else 0
