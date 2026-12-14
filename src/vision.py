"""Vision (LOS/FOV) + Guard FSM.

Owner: Ahmed Saber

This file combines:
- line of sight / field of view helpers
- GuardState / GuardFSM (patrol, chase, search, return)
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math

from src.grid import Grid

Position = tuple[int, int]


# -----------------------------
# Vision
# -----------------------------

def tile_distance(a: Position, b: Position) -> float:
    """Euclidean distance between two tiles."""
    raise NotImplementedError("TODO(Ahmed Saber): tile_distance")


def bresenham(a: Position, b: Position) -> list[Position]:
    """Tiles on the line from a to b (inclusive)."""
    raise NotImplementedError("TODO(Ahmed Saber): bresenham")


def has_line_of_sight(grid: Grid, a: Position, b: Position) -> bool:
    """True when no wall blocks the line between a and b."""
    raise NotImplementedError("TODO(Ahmed Saber): has_line_of_sight")


def facing_vector(facing: tuple[int, int] | str) -> tuple[float, float]:
    """Normalize facing to a unit vector. Accepts (dx,dy) or up/right/down/left."""
    raise NotImplementedError("TODO(Ahmed Saber): facing_vector")


def in_field_of_view(
    origin: Position,
    facing: tuple[int, int] | str,
    target: Position,
    fov_degrees: float,
    vision_range: float,
) -> bool:
    """True when target is inside range and inside the FOV cone."""
    raise NotImplementedError("TODO(Ahmed Saber): in_field_of_view")


def can_see(
    grid: Grid,
    origin: Position,
    facing: tuple[int, int] | str,
    target: Position,
    vision_range: float,
    fov_degrees: float,
) -> bool:
    """True when target is in FOV and visible by line of sight."""
    raise NotImplementedError("TODO(Ahmed Saber): can_see")


def visible_tiles(
    grid: Grid,
    origin: Position,
    facing: tuple[int, int] | str,
    vision_range: float,
    fov_degrees: float,
) -> set[Position]:
    """Tiles visible from origin (used for debug drawing)."""
    raise NotImplementedError("TODO(Ahmed Saber): visible_tiles")


# -----------------------------
# FSM
# -----------------------------

class GuardState(str, Enum):
    PATROL = "PATROL"
    CHASE = "CHASE"
    SEARCH = "SEARCH"
    RETURN = "RETURN"


@dataclass
class FSMConfig:
    suspicion_time: float = 0.25
    search_duration: float = 2.5


class GuardFSM:
    """Turns perception into a guard state."""

    def __init__(self, config: FSMConfig | None = None) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.__init__")

    @property
    def state(self) -> GuardState:
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.state")

    @property
    def last_seen(self) -> Position | None:
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.last_seen")

    def reset(self) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.reset")

    def update(
        self,
        sees_player: bool,
        player_pos: Position,
        reached_last_seen: bool,
        dt: float,
    ) -> GuardState:
        """Advance FSM by dt and return new state."""
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.update")
