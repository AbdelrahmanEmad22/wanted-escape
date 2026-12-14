"""Load and validate level JSON files.

Owner: Ahmed Saber (with Abdelrahman for integration)
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from src.grid import Grid

Position = tuple[int, int]


@dataclass
class GuardSpawn:
    name: str
    tile: Position
    patrol: list[Position]
    facing: tuple[int, int] = (1, 0)


@dataclass
class Level:
    name: str
    grid: Grid
    player_start: Position
    exit_tile: Position
    loot: list[Position]
    guards: list[GuardSpawn]
    time_limit: float = 90.0
    par_time: float = 60.0
    source: Path | None = None

    @property
    def rows(self) -> list[str]:
        return self.grid.to_rows()


def load_level(path: str | Path) -> Level:
    """Read JSON level file and return a validated Level."""
    raise NotImplementedError("TODO(Saber/Abdelrahman): load_level")


def list_levels(folder: str | Path) -> list[Path]:
    """Return sorted level JSON files from a folder."""
    raise NotImplementedError("TODO(Saber/Abdelrahman): list_levels")
