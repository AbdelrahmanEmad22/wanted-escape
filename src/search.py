"""Search algorithms + result container.

Owner: Ahmed Harby

Implement:
- SearchResult.length / summary
- heuristic_manhattan, heuristic_euclidean
- reconstruct_path
- bfs, dfs, a_star, greedy_best_first
- search_by_name
"""

from __future__ import annotations

from dataclasses import dataclass, field
from collections.abc import Callable
import time
import heapq
from collections import deque

from src.grid import Grid

Position = tuple[int, int]
CostFn = Callable[[Position], float]
HeuristicFn = Callable[[Position, Position], float]


@dataclass
class SearchResult:
    algorithm: str
    found: bool
    path: list[Position] = field(default_factory=list)
    nodes_expanded: int = 0
    cost: float = 0.0
    elapsed_ms: float = 0.0

    @property
    def length(self) -> int:
        """Number of moves (0 for missing or single-tile path)."""
        raise NotImplementedError("TODO(Ahmed Harby): SearchResult.length")

    def summary(self) -> str:
        """One-line summary for debug/benchmark."""
        raise NotImplementedError("TODO(Ahmed Harby): SearchResult.summary")


def heuristic_manhattan(a: Position, b: Position) -> float:
    """|ax-bx| + |ay-by|"""
    raise NotImplementedError("TODO(Ahmed Harby): heuristic_manhattan")


def heuristic_euclidean(a: Position, b: Position) -> float:
    raise NotImplementedError("TODO(Ahmed Harby): heuristic_euclidean")


def reconstruct_path(came_from: dict[Position, Position | None], current: Position) -> list[Position]:
    """Walk came_from backwards and return path start -> current."""
    raise NotImplementedError("TODO(Ahmed Harby): reconstruct_path")


def bfs(grid: Grid, start: Position, goal: Position) -> SearchResult:
    """Breadth-first search (FIFO). Optimal for unit cost."""
    raise NotImplementedError("TODO(Ahmed Harby): bfs")


def dfs(grid: Grid, start: Position, goal: Position) -> SearchResult:
    """Depth-first search (LIFO). Not optimal."""
    raise NotImplementedError("TODO(Ahmed Harby): dfs")


def a_star(
    grid: Grid,
    start: Position,
    goal: Position,
    cost_fn: CostFn | None = None,
    heuristic: HeuristicFn = heuristic_manhattan,
) -> SearchResult:
    """A*: f = g + h. Optimal when h is admissible."""
    raise NotImplementedError("TODO(Ahmed Harby): a_star")


def greedy_best_first(
    grid: Grid,
    start: Position,
    goal: Position,
    heuristic: HeuristicFn = heuristic_manhattan,
) -> SearchResult:
    """Greedy best-first: uses h only (not optimal)."""
    raise NotImplementedError("TODO(Ahmed Harby): greedy_best_first")


def search_by_name(name: str, grid: Grid, start: Position, goal: Position) -> SearchResult:
    """Dispatch by name: bfs / dfs / a_star. Unknown -> bfs."""
    raise NotImplementedError("TODO(Ahmed Harby): search_by_name")
