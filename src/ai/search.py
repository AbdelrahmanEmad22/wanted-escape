"""BFS / DFS / A* / Greedy pathfinding.

Owner: Ahmed Harby (Search & Guard Navigation)

All algorithms return a :class:`~src.ai.metrics.SearchResult`.

Rules
-----
- ``bfs`` / ``dfs`` use unit step cost.
- ``a_star`` uses ``cost_fn(pos)`` as the **entry cost** of a tile (default 1.0).
- Heuristics must be admissible on a 4-connected grid.
- ``start == goal`` -> ``found=True``, ``path=[start]``, ``length == 0``.
- Unreachable goal -> ``found=False``, ``path == []``.
- ``nodes_expanded`` counts every node popped from the frontier.
- ``elapsed_ms`` is wall-clock time of the search only.

TODO(Ahmed Harby): implement every function body below.
"""

from __future__ import annotations

from collections.abc import Callable

from src.ai.metrics import SearchResult
from src.grid import Grid

Position = tuple[int, int]
CostFn = Callable[[Position], float]
HeuristicFn = Callable[[Position, Position], float]


def heuristic_manhattan(a: Position, b: Position) -> float:
    """Admissible heuristic: ``|ax-bx| + |ay-by|``."""
    raise NotImplementedError("TODO(Ahmed Harby): heuristic_manhattan")


def heuristic_euclidean(a: Position, b: Position) -> float:
    """Euclidean distance (also admissible)."""
    raise NotImplementedError("TODO(Ahmed Harby): heuristic_euclidean")


def reconstruct_path(
    came_from: dict[Position, Position | None],
    current: Position,
) -> list[Position]:
    """Walk ``came_from`` backwards and return the path from start to ``current``."""
    raise NotImplementedError("TODO(Ahmed Harby): reconstruct_path")


def _entry_cost(pos: Position, cost_fn: CostFn | None) -> float:
    """Cost of entering ``pos``: ``cost_fn(pos)`` or 1.0."""
    raise NotImplementedError("TODO(Ahmed Harby): _entry_cost")


def _path_cost(path: list[Position], cost_fn: CostFn | None) -> float:
    """Sum of entry costs along ``path`` (the start tile is not entered)."""
    raise NotImplementedError("TODO(Ahmed Harby): _path_cost")


def bfs(grid: Grid, start: Position, goal: Position) -> SearchResult:
    """Breadth-first search: FIFO frontier, optimal on unit costs."""
    raise NotImplementedError("TODO(Ahmed Harby): bfs")


def dfs(grid: Grid, start: Position, goal: Position) -> SearchResult:
    """Depth-first search: LIFO frontier, not optimal."""
    raise NotImplementedError("TODO(Ahmed Harby): dfs")


def a_star(
    grid: Grid,
    start: Position,
    goal: Position,
    cost_fn: CostFn | None = None,
    heuristic: HeuristicFn = heuristic_manhattan,
) -> SearchResult:
    """A*: priority queue ordered by ``f = g + h`` (optimal with admissible ``h``)."""
    raise NotImplementedError("TODO(Ahmed Harby): a_star")


def greedy_best_first(
    grid: Grid,
    start: Position,
    goal: Position,
    heuristic: HeuristicFn = heuristic_manhattan,
) -> SearchResult:
    """Greedy best-first: order by ``h`` only (fast, not optimal)."""
    raise NotImplementedError("TODO(Ahmed Harby): greedy_best_first")


def search_by_name(name: str, grid: Grid, start: Position, goal: Position) -> SearchResult:
    """Dispatch by name: ``bfs`` | ``dfs`` | ``a_star`` (case-insensitive).

    Unknown names fall back to BFS.
    """
    raise NotImplementedError("TODO(Ahmed Harby): search_by_name")
