"""Danger-weighted A* used for the player hint (F3).

Owner: Abdelrahman Emad (World & Player AI)

The same A* from :mod:`src.ai.search` is reused with a different cost function:
tiles inside a guard's vision are expensive, so the returned route is *safer*
(and possibly longer) than the shortest route.

TODO(Abdelrahman): implement every function body below.
"""

from __future__ import annotations

from src.ai.metrics import SearchResult
from src.entities import Guard
from src.grid import Grid

Position = tuple[int, int]


def build_danger_map(
    grid: Grid,
    guards: list[Guard],
    vision_range: float,
    fov_degrees: float,
) -> dict[Position, float]:
    """Danger value for every tile a guard can currently see.

    Suggested formula: for each visible tile, ``1 / (1 + distance)`` (max over
    guards wins); give the guard's own tile a high value (e.g. 2.0).
    """
    raise NotImplementedError("TODO(Abdelrahman): build_danger_map")


def find_safe_route(
    grid: Grid,
    start: Position,
    goal: Position,
    danger: dict[Position, float],
    danger_weight: float = 3.0,
) -> SearchResult:
    """A* where ``cost_fn(pos) = 1 + danger.get(pos, 0) * danger_weight``."""
    raise NotImplementedError("TODO(Abdelrahman): find_safe_route")


def suggest_route(
    grid: Grid,
    player_pos: Position,
    goal: Position,
    guards: list[Guard],
    vision_range: float,
    fov_degrees: float,
) -> tuple[SearchResult, dict[Position, float]]:
    """Build the danger map and return ``(safe_route, danger_map)`` for drawing."""
    raise NotImplementedError("TODO(Abdelrahman): suggest_route")
