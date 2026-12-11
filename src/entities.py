"""Player and guard entities.

Owner: Abdelrahman Emad (Player) / Ahmed Harby (Guard movement fields)

Entities only hold state and small movement helpers. Decision making lives in
``src.ai`` so each module can be tested and explained separately.

TODO(owner): implement the method bodies below.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from src import config


@dataclass
class Player:
    """The wanted fugitive controlled by the player."""

    spawn: tuple[int, int]
    pos: tuple[int, int] = field(init=False)
    facing: tuple[int, int] = (0, 1)
    loot: int = 0
    alive: bool = True
    move_cooldown: float = 0.0

    def __post_init__(self) -> None:
        """Set ``pos`` to ``spawn``."""
        raise NotImplementedError("TODO(Abdelrahman): Player.__post_init__")

    def reset(self) -> None:
        """Restore spawn position, facing, loot, alive flag and cooldown."""
        raise NotImplementedError("TODO(Abdelrahman): Player.reset")

    def tick(self, dt: float) -> None:
        """Reduce the move cooldown by ``dt`` (never below 0)."""
        raise NotImplementedError("TODO(Abdelrahman): Player.tick")

    def try_move(self, grid, dx: int, dy: int) -> bool:
        """Move one tile if allowed.

        Rules: ignore (0, 0); always update ``facing``; refuse while
        ``move_cooldown > 0``; refuse walls (``grid.is_walkable``); on success set
        ``pos`` and ``move_cooldown = config.PLAYER_MOVE_COOLDOWN``.

        Returns True only when the player actually moved.
        """
        raise NotImplementedError("TODO(Abdelrahman): Player.try_move")


@dataclass
class Guard:
    """A guard with a patrol route and a path it is currently following.

    ``progress`` is 0..1 between ``pos`` and the next tile in ``path`` and is
    only used for smooth rendering.
    """

    spawn: tuple[int, int]
    patrol: list[tuple[int, int]]
    pos: tuple[int, int] = field(init=False)
    facing: tuple[int, int] = (0, 1)
    path: list[tuple[int, int]] = field(default_factory=list)
    path_index: int = 0
    progress: float = 0.0
    state: str = "PATROL"

    def __post_init__(self) -> None:
        """Set ``pos`` to ``spawn``; ensure ``patrol`` is not empty."""
        raise NotImplementedError("TODO(Ahmed Harby): Guard.__post_init__")

    def reset(self) -> None:
        """Restore spawn position, facing, path, index, progress and state."""
        raise NotImplementedError("TODO(Ahmed Harby): Guard.reset")

    def render_position(self) -> tuple[float, float]:
        """Float tile position interpolated by ``progress`` for smooth drawing."""
        raise NotImplementedError("TODO(Ahmed Harby): Guard.render_position")

    def tile_center(self) -> tuple[float, float]:
        """Render position shifted to the tile centre (x + 0.5, y + 0.5)."""
        raise NotImplementedError("TODO(Ahmed Harby): Guard.tile_center")
