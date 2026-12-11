"""Tile map model.

Owner: Abdelrahman Emad (World & Player AI)

Coordinates are ``(x, y)`` = (column, row). ``Grid.rows[y][x]`` is the tile.
Special characters (P/G/L) are normalised to floor by :mod:`src.level_loader`;
only ``#`` blocks movement. Danger values live on the side (a cost layer) so the
AI can build cost maps without mutating the map itself.

TODO(Abdelrahman): implement every method body below.
"""

from __future__ import annotations

WALL = "#"
FLOOR = "."
EXIT = "E"
LOOT = "L"
PLAYER = "P"
GUARD = "G"

WALKABLE_CHARS = {FLOOR, EXIT, LOOT, PLAYER, GUARD}
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # up, right, down, left


class Grid:
    """A rectangular tile map with 4-directional movement."""

    def __init__(self, rows: list[str] | list[list[str]], danger_weight: float = 2.5) -> None:
        """Validate that ``rows`` is rectangular and store the tiles.

        Raise ``ValueError`` if ``rows`` is empty or rows have different widths.
        Store: ``rows`` (list[list[str]]), ``width``, ``height``, ``danger_weight``,
        and an empty danger dict ``_danger``.
        """
        raise NotImplementedError("TODO(Abdelrahman): Grid.__init__")

    @classmethod
    def from_rows(cls, rows: list[str], danger_weight: float = 2.5) -> "Grid":
        """Build a grid from a list of row strings."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.from_rows")

    # -- queries ----------------------------------------------------------
    def in_bounds(self, pos: tuple[int, int]) -> bool:
        """True when ``pos`` is inside the map."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.in_bounds")

    def char_at(self, pos: tuple[int, int]) -> str:
        """Tile character, or ``WALL`` when ``pos`` is outside the map."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.char_at")

    def is_walkable(self, pos: tuple[int, int]) -> bool:
        """True when ``pos`` is inside the map and is not a wall."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.is_walkable")

    def neighbors(self, pos: tuple[int, int]) -> list[tuple[int, int]]:
        """Walkable 4-neighbours, in ``DIRECTIONS`` order."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.neighbors")

    def floor_tiles(self) -> list[tuple[int, int]]:
        """Every non-wall tile, in row-major order."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.floor_tiles")

    # -- danger / cost ----------------------------------------------------
    def set_danger(self, pos: tuple[int, int], value: float) -> None:
        """Set the danger value of a tile."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.set_danger")

    def add_danger(self, pos: tuple[int, int], value: float) -> None:
        """Add to the danger value of a tile."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.add_danger")

    def danger_at(self, pos: tuple[int, int]) -> float:
        """Danger value of a tile (0.0 when unset)."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.danger_at")

    def clear_danger(self) -> None:
        """Reset the whole danger layer."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.clear_danger")

    def cost_of(self, pos: tuple[int, int]) -> float:
        """Entry cost used by A*: ``1.0 + danger_at(pos) * danger_weight``."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.cost_of")

    # -- copying ----------------------------------------------------------
    def copy(self) -> "Grid":
        """Deep copy of the tiles and danger layer (no shared mutable state)."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.copy")

    def to_rows(self) -> list[str]:
        """Return the map back as a list of strings."""
        raise NotImplementedError("TODO(Abdelrahman): Grid.to_rows")
