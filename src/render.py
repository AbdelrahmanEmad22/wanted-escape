"""World rendering (draw only, no game logic).

Owner: Abdelrahman Emad
"""

from __future__ import annotations

import pygame

from src.entities import Guard, Player
from src.level_loader import Level


class WorldRenderer:
    def __init__(self, screen: pygame.Surface) -> None:
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer.__init__")

    def draw(self, level: Level, player: Player, guards: list[Guard], loot: set[tuple[int, int]], debug: bool = False) -> None:
        """Draw tiles, exit, loot, guards, player (and debug info if enabled)."""
        raise NotImplementedError("TODO(Abdelrahman): WorldRenderer.draw")
