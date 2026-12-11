"""Keyboard-driven menus.

Owner: Ahmed Saber (Perception, Content & Presentation)

TODO(Ahmed Saber): implement the method bodies below.
"""

from __future__ import annotations

import pygame


class Menu:
    def __init__(self, title: str, options: list[tuple[str, str]], subtitle: str = "") -> None:
        """Store the title, the ``(label, action)`` options and the selected index."""
        raise NotImplementedError("TODO(Ahmed Saber): Menu.__init__")

    @property
    def selected_action(self) -> str | None:
        """Action string of the highlighted option."""
        raise NotImplementedError("TODO(Ahmed Saber): Menu.selected_action")

    def move(self, delta: int) -> None:
        """Move the selection up/down, wrapping around."""
        raise NotImplementedError("TODO(Ahmed Saber): Menu.move")

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """Map Up/Down/Enter to selection changes; return the chosen action."""
        raise NotImplementedError("TODO(Ahmed Saber): Menu.handle_event")

    def draw(self, screen: pygame.Surface) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): Menu.draw")


def build_main_menu(has_scores: bool = True) -> Menu:
    raise NotImplementedError("TODO(Ahmed Saber): build_main_menu")


def build_pause_menu() -> Menu:
    raise NotImplementedError("TODO(Ahmed Saber): build_pause_menu")


def build_settings_menu(difficulty: str, debug: bool) -> Menu:
    raise NotImplementedError("TODO(Ahmed Saber): build_settings_menu")
