"""Shared constants and difficulty settings."""

from __future__ import annotations

from dataclasses import dataclass

# Window
TITLE = "Wanted Escape"
WINDOW_WIDTH = 960
WINDOW_HEIGHT = 640
TILE_SIZE = 32
FPS = 60

# Colors (RGB)
COLOR_BG = (18, 18, 24)
COLOR_WALL = (46, 50, 68)
COLOR_WALL_EDGE = (62, 68, 92)
COLOR_FLOOR = (28, 30, 40)
COLOR_FLOOR_ALT = (31, 34, 45)
COLOR_GRID_LINE = (38, 41, 54)
COLOR_PLAYER = (255, 196, 61)
COLOR_GUARD = (238, 75, 75)
COLOR_GUARD_ALERT = (255, 130, 45)
COLOR_VISION = (255, 255, 120)
COLOR_LOOT = (86, 214, 140)
COLOR_EXIT = (110, 170, 255)
COLOR_TEXT = (235, 238, 245)
COLOR_MUTED = (140, 146, 165)
COLOR_HUD_BG = (12, 13, 18)
COLOR_ACCENT = (255, 196, 61)
COLOR_DANGER = (238, 75, 75)

# Gameplay
PLAYER_MOVE_COOLDOWN = 0.11
CATCH_RADIUS = 0.55
DEBUG_DEFAULT = False


@dataclass(frozen=True)
class DifficultyProfile:
    name: str
    guard_speed: float
    vision_range: float
    fov_degrees: float
    replan_interval: float
    suspicion_time: float
    search_duration: float
    algorithm: str  # dfs | bfs | a_star


DIFFICULTIES: dict[str, DifficultyProfile] = {
    "easy": DifficultyProfile(
        name="Easy",
        guard_speed=1.5,
        vision_range=4.0,
        fov_degrees=75.0,
        replan_interval=0.60,
        suspicion_time=0.35,
        search_duration=2.0,
        algorithm="dfs",
    ),
    "normal": DifficultyProfile(
        name="Normal",
        guard_speed=2.2,
        vision_range=5.5,
        fov_degrees=100.0,
        replan_interval=0.35,
        suspicion_time=0.20,
        search_duration=2.5,
        algorithm="bfs",
    ),
    "hard": DifficultyProfile(
        name="Hard",
        guard_speed=3.0,
        vision_range=7.0,
        fov_degrees=120.0,
        replan_interval=0.20,
        suspicion_time=0.10,
        search_duration=3.0,
        algorithm="a_star",
    ),
}

DIFFICULTY_ORDER = ["easy", "normal", "hard"]


def get_difficulty(key: str) -> DifficultyProfile:
    return DIFFICULTIES.get(key, DIFFICULTIES["normal"])
