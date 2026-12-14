"""Guard navigation: FSM state -> target -> search path -> movement.

Owner: Ahmed Harby
"""

from __future__ import annotations

from src.config import DifficultyProfile
from src.entities import Guard
from src.grid import Grid
from src.search import SearchResult, search_by_name
from src.vision import GuardState, GuardFSM

Position = tuple[int, int]


class GuardBrain:
    def __init__(self, grid: Grid, guard: Guard, algorithm: str, profile: DifficultyProfile) -> None:
        """Store grid/guard/profile, create FSM, set initial patrol target."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain.__init__")

    def reset(self) -> None:
        """Reset FSM, path, timers and patrol pointer."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain.reset")

    def update(self, dt: float, player_pos: Position, sees_player: bool) -> None:
        """Update FSM, choose target, replan when needed, then move."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain.update")
