"""HUD and menus.

Owner: Ahmed Saber
"""

from __future__ import annotations

import pygame


class HUD:
    def __init__(self, screen: pygame.Surface) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): HUD.__init__")

    def draw_top_bar(self, level_name: str, loot_left: int, loot_total: int, time_left: float, score: int, difficulty: str) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_top_bar")

    def draw_debug(self, lines: list[str]) -> None:
        """Small debug text (algorithm, nodes, state...)."""
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_debug")

    def draw_message(self, title: str, subtitle: str = "") -> None:
        """Used for pause / win / lose screens."""
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_message")


class Menu:
    def __init__(self, title: str, options: list[str]) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): Menu.__init__")

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """Return selected option text when Enter is pressed."""
        raise NotImplementedError("TODO(Ahmed Saber): Menu.handle_event")

    def draw(self, screen: pygame.Surface) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): Menu.draw")
