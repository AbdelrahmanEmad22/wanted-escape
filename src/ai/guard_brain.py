"""Guard navigation: turn the FSM state into a path and move the guard.

Owner: Ahmed Harby (Search & Guard Navigation)

The brain owns ``last_result`` (the latest :class:`SearchResult`) so the debug
overlay can show ``nodes_expanded`` and search time.

TODO(Ahmed Harby): implement every method body below.
"""

from __future__ import annotations

from src.ai.fsm import GuardState
from src.ai.metrics import SearchResult
from src.config import DifficultyProfile
from src.entities import Guard
from src.grid import Grid

Position = tuple[int, int]


class GuardBrain:
    def __init__(
        self,
        grid: Grid,
        guard: Guard,
        algorithm: str,
        profile: DifficultyProfile,
    ) -> None:
        """Store the grid/guard/config and create the guard's FSM and patrol pointer."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain.__init__")

    @property
    def last_result(self) -> SearchResult | None:
        """Latest search result (for the debug overlay)."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain.last_result")

    def reset(self) -> None:
        """Reset the FSM, patrol pointer, path and last result."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain.reset")

    def update(self, dt: float, player_pos: Position, sees_player: bool) -> None:
        """FSM -> choose target -> maybe replan -> advance movement."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain.update")

    def _choose_target(self, state: GuardState, player_pos: Position) -> Position | None:
        """Target tile for the current state (patrol point / player / last seen)."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain._choose_target")

    def _reached_last_seen(self) -> bool:
        """True when the guard is standing on the last-seen tile."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain._reached_last_seen")

    def _should_replan(self, state: GuardState, target: Position, dt: float) -> bool:
        """Replan when the target/state changed or ``replan_interval`` elapsed."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain._should_replan")

    def _plan(self, target: Position, state: GuardState) -> None:
        """Run the configured search and store the path + ``last_result``."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain._plan")

    def _advance(self, dt: float) -> None:
        """Move along ``guard.path`` at ``profile.guard_speed`` tiles/second."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain._advance")

    def _face_towards(self, tile: Position) -> None:
        """Set the guard facing based on the next tile."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain._face_towards")

    def _on_tile_reached(self) -> None:
        """Notify the FSM and advance the patrol pointer when a tile is reached."""
        raise NotImplementedError("TODO(Ahmed Harby): GuardBrain._on_tile_reached")
