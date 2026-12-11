"""World rendering: tiles, exit, loot, player, guards and vision cones.

Owner: Abdelrahman Emad (World & Player AI)

The renderer only draws — it must never change game state.

TODO(Abdelrahman): implement every method body below.
"""

from __future__ import annotations

import pygame

from src.entities import Guard, Player
from src.level_loader import Level


class WorldRenderer:
    def __init__(self, screen: pygame.Surface) -> None:
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer.__init__")

    def compute_offset(self, grid) -> tuple[int, int]:
        """Centre the map inside the window; store and return the offset."""
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer.compute_offset")

    def world_to_screen(self, pos: tuple[float, float]) -> tuple[float, float]:
        """Convert a tile position to a pixel position."""
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer.world_to_screen")

    def tile_rect(self, pos: tuple[int, int]) -> pygame.Rect:
        """Pixel rectangle of a tile."""
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer.tile_rect")

    def draw(
        self,
        level: Level,
        player: Player,
        guards: list[Guard],
        loot: set[tuple[int, int]],
        debug: bool = False,
    ) -> None:
        """Draw the whole world for one frame."""
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer.draw")

    def _draw_tiles(self, level: Level) -> None:
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer._draw_tiles")

    def _draw_exit(self, level: Level) -> None:
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer._draw_exit")

    def _draw_loot(self, loot: set[tuple[int, int]]) -> None:
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer._draw_loot")

    def _draw_vision(self, guards: list[Guard], vision_range: float, fov_degrees: float) -> None:
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer._draw_vision")

    def _draw_player(self, player: Player) -> None:
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer._draw_player")

    def _draw_guard(self, guard: Guard) -> None:
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer._draw_guard")
