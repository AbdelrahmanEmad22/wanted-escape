"""Line of sight, field of view and hearing.

Owner: Ahmed Saber (Perception, Content & Presentation)

TODO(Ahmed Saber): implement every function body below.
"""

from __future__ import annotations

from src.grid import Grid

Position = tuple[int, int]


def tile_distance(a: Position, b: Position) -> float:
    """Euclidean distance between two tiles, in tiles."""
    raise NotImplementedError("TODO(Ahmed Saber): tile_distance")


def bresenham(a: Position, b: Position) -> list[Position]:
    """All tiles on the Bresenham line from ``a`` to ``b`` (inclusive)."""
    raise NotImplementedError("TODO(Ahmed Saber): bresenham")


def has_line_of_sight(grid: Grid, a: Position, b: Position) -> bool:
    """True when no wall strictly between ``a`` and ``b`` blocks the line."""
    raise NotImplementedError("TODO(Ahmed Saber): has_line_of_sight")


def facing_vector(facing: tuple[int, int] | str) -> tuple[float, float]:
    """Normalise facing to a unit vector.

    Accepts ``(dx, dy)`` or ``"up" | "right" | "down" | "left"``.
    """
    raise NotImplementedError("TODO(Ahmed Saber): facing_vector")


def in_field_of_view(
    origin: Position,
    facing: tuple[int, int] | str,
    target: Position,
    fov_degrees: float,
    vision_range: float,
) -> bool:
    """True when ``target`` is inside the cone (angle <= fov/2 and within range)."""
    raise NotImplementedError("TODO(Ahmed Saber): in_field_of_view")


def can_see(
    grid: Grid,
    origin: Position,
    facing: tuple[int, int] | str,
    target: Position,
    vision_range: float,
    fov_degrees: float,
) -> bool:
    """Full visibility test: range AND field of view AND line of sight."""
    raise NotImplementedError("TODO(Ahmed Saber): can_see")


def visible_tiles(
    grid: Grid,
    origin: Position,
    facing: tuple[int, int] | str,
    vision_range: float,
    fov_degrees: float,
) -> set[Position]:
    """Tiles visible from ``origin`` (used by the debug vision cone)."""
    raise NotImplementedError("TODO(Ahmed Saber): visible_tiles")


def cone_points(
    origin: Position,
    facing: tuple[int, int] | str,
    vision_range: float,
    fov_degrees: float,
) -> list[tuple[float, float]]:
    """Polygon points (tile units) for drawing a translucent vision cone."""
    raise NotImplementedError("TODO(Ahmed Saber): cone_points")


def hearing_radius(profile_range: float) -> float:
    """How far a guard hears noise, derived from its vision range."""
    raise NotImplementedError("TODO(Ahmed Saber): hearing_radius")


def direction_to_facing(dx: int, dy: int) -> tuple[int, int]:
    """Convert a movement delta into a dominant 4-way facing vector."""
    raise NotImplementedError("TODO(Ahmed Saber): direction_to_facing")
