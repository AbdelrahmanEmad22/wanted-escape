"""Game loop and integration.

Owner: Abdelrahman Emad

This file connects: grid, level, player, guards, search, vision/FSM, render, UI.
Keep it simple: menu -> playing -> win/lose.
"""

from __future__ import annotations

from enum import Enum
import pygame

from src import config
from src.entities import Guard, Player
from src.level_loader import Level, list_levels
from src.render import WorldRenderer
from src.ui import HUD, Menu


class State(Enum):
    MENU = "MENU"
    PLAYING = "PLAYING"
    PAUSED = "PAUSED"
    WON = "WON"
    LOST = "LOST"


class Game:
    """Top-level game object."""

    def __init__(self) -> None:
        """Init pygame/window/clock, load levels, create renderer/HUD/menu."""
        raise NotImplementedError("TODO(Abdelrahman): Game.__init__")

    def run(self) -> None:
        """Main loop: handle events -> update(dt) -> draw."""
        raise NotImplementedError("TODO(Abdelrahman): Game.run")

    def handle_events(self) -> None:
        """Keyboard/input for current state."""
        raise NotImplementedError("TODO(Abdelrahman): Game.handle_events")

    def start_level(self, index: int) -> None:
        """Load level and create player/guards/brains/timer/score."""
        raise NotImplementedError("TODO(Abdelrahman): Game.start_level")

    def update(self, dt: float) -> None:
        """Move player, update guards, collect loot, check win/lose."""
        raise NotImplementedError("TODO(Abdelrahman): Game.update")

    def draw(self) -> None:
        """Draw world + HUD + menu/messages."""
        raise NotImplementedError("TODO(Abdelrahman): Game.draw")
