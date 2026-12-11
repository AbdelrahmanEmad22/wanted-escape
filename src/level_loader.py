"""Level loading and validation.

Owner: Abdelrahman Emad (loader) + Ahmed Saber (level JSON content)

Level JSON schema::

    {
      "name": "Back Alley",
      "difficulty": "easy",
      "time_limit": 150,
      "par_time": 45,
      "order": 1,
      "rows": [
        "#########################",
        "#P....#.......#.....#...#",
        "#.......................#"
      ],
      "guards": [
        {"patrol": [[17, 6], [12, 10], [17, 3]]}
      ]
    }

Characters: ``#`` wall, ``.`` floor, ``P`` player, ``E`` exit, ``L`` loot,
``G`` guard. ``P/G/L`` are normalised to floor; ``E`` stays.

``guards`` is matched to the ``G`` characters in row-major order. Patrol
waypoints must be walkable.

TODO(Abdelrahman): implement the loader and validation helpers.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from src.grid import EXIT, FLOOR, GUARD, LOOT, PLAYER, Grid

DEFAULT_LEVELS_DIR = Path(__file__).resolve().parent.parent / "data" / "levels"


@dataclass
class Level:
    key: str
    name: str
    difficulty: str
    grid: Grid
    player_spawn: tuple[int, int]
    exit: tuple[int, int]
    loot: set[tuple[int, int]] = field(default_factory=set)
    guards: list[dict] = field(default_factory=list)
    time_limit: float = 120.0
    par_time: float = 60.0
    order: int = 0


class LevelError(ValueError):
    """Raised when a level file is malformed."""


def _parse_rows(
    raw_rows: list[str],
) -> tuple[list[str], tuple[int, int], tuple[int, int], set, list]:
    """Validate the map characters and split them into spawn / exit / loot / guards.

    Must raise :class:`LevelError` for: empty map, non-rectangular rows, too
    narrow map, more than one ``P`` or ``E``, or an unknown character.
    """
    raise NotImplementedError("TODO(Abdelrahman): _parse_rows")


def _validate_guards(
    grid: Grid,
    guard_spawns: list[tuple[int, int]],
    raw_guards: list[dict],
) -> list[dict]:
    """Match the JSON guard configs to the ``G`` tiles and validate patrols.

    Returns ``[{"spawn": spawn, "patrol": [waypoint, ...]}, ...]``.
    Raise :class:`LevelError` when the counts differ or a waypoint is a wall.
    """
    raise NotImplementedError("TODO(Abdelrahman): _validate_guards")


def _assert_connected(
    grid: Grid,
    start: tuple[int, int],
    targets: set[tuple[int, int]],
) -> None:
    """BFS from ``start``; raise :class:`LevelError` if any target is unreachable."""
    raise NotImplementedError("TODO(Abdelrahman): _assert_connected")


def load_level(path: str | Path) -> Level:
    """Read a level JSON file, validate it and return a :class:`Level`."""
    raise NotImplementedError("TODO(Abdelrahman): load_level")


def list_levels(directory: str | Path | None = None) -> list[Level]:
    """Load every ``*.json`` in ``directory`` (default ``data/levels``), sorted by order."""
    raise NotImplementedError("TODO(Abdelrahman): list_levels")
