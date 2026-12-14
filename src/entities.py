"""Player and guard entities.

Owner: shared file (split by function)
- Abdelrahman: Player
- Harby: Guard movement/render-position helpers

This file only stores entity data/movement. Search, vision and FSM live in
`src/search.py` and `src/vision.py` so each member can explain their part.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from src import config

Position = tuple[int, int]


@dataclass
class Player:
    """The player (the wanted fugitive).

    Abdelrahman owns this class.
    """

    tile: Position
    move_cooldown: float = config.PLAYER_MOVE_COOLDOWN
    _cooldown_left: float = 0.0
    last_dir: tuple[int, int] = (1, 0)

    def reset(self, tile: Position) -> None:
        """Reset position, cooldown and facing."""
        raise NotImplementedError("TODO(Abdelrahman): Player.reset")

    def tick(self, dt: float) -> None:
        """Decrease movement cooldown by dt."""
        raise NotImplementedError("TODO(Abdelrahman): Player.tick")

    def try_move(self, direction: tuple[int, int], grid) -> bool:
        """Move one tile if cooldown is ready and tile is walkable."""
        raise NotImplementedError("TODO(Abdelrahman): Player.try_move")


@dataclass
class Guard:
    """A guard enemy (data + smooth movement only).

    Harby owns movement helpers in this class.
    """

    name: str
    tile: Position
    spawn: Position
    patrol: list[Position]
    facing: tuple[int, int] = (1, 0)
    path: list[Position] = field(default_factory=list)
    speed: float = 2.0
    _progress: float = 0.0

    def reset(self, spawn: Position | None = None) -> None:
        """Reset guard to spawn and clear path/progress."""
        raise NotImplementedError("TODO(Ahmed Harby): Guard.reset")

    @property
    def render_position(self) -> tuple[float, float]:
        """Current visual position (for smooth movement between tiles)."""
        raise NotImplementedError("TODO(Ahmed Harby): Guard.render_position")

    def tile_center(self) -> tuple[float, float]:
        """Center of the current tile as float."""
        raise NotImplementedError("TODO(Ahmed Harby): Guard.tile_center")
