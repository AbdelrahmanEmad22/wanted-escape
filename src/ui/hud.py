"""HUD: top bar, debug overlay, pause/end screens, hint, leaderboard, replay bar.

Owner: Ahmed Saber (Perception, Content & Presentation)

TODO(Ahmed Saber): implement every method body below.
"""

from __future__ import annotations

import pygame

from src.ai.metrics import SearchResult


class HUD:
    def __init__(self, screen: pygame.Surface) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): HUD.__init__")

    def draw_top_bar(
        self,
        level,
        player,
        loot_total: int,
        time_left: float,
        score: int,
        difficulty: str,
    ) -> None:
        """Level name, loot counter, timer, score and difficulty."""
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_top_bar")

    def draw_debug(self, renderer, grid, player, guards, results) -> None:
        """Paths, vision cones, FSM states and node counts (F1 overlay)."""
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_debug")

    def draw_pause(self) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_pause")

    def draw_end(
        self,
        won: bool,
        score: int,
        time_left: float,
        detections: int,
        loot: int,
        loot_total: int,
    ) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_end")

    def draw_hint(self, renderer, hint: SearchResult | None) -> None:
        """Draw the F3 safe route."""
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_hint")

    def draw_leaderboard(self, level_name: str, entries: list[dict], index: int, total: int) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_leaderboard")

    def draw_replay_bar(self, progress: float) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): HUD.draw_replay_bar")
