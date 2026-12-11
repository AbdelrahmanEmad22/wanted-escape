"""Guard finite-state machine.

Owner: Ahmed Saber (Perception, Content & Presentation)

States and transitions
----------------------
::

    PATROL  --sees for suspicion_time--> CHASE
    CHASE   --loses sight-->             SEARCH (last seen tile)
    SEARCH  --reached last seen-->       wait search_duration -> RETURN
    RETURN  --patrol reached-->          PATROL
    any     --on_heard(pos)-->           SEARCH (pos)

TODO(Ahmed Saber): implement the method bodies below.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

Position = tuple[int, int]


class GuardState(str, Enum):
    PATROL = "PATROL"
    CHASE = "CHASE"
    SEARCH = "SEARCH"
    RETURN = "RETURN"


@dataclass
class FSMConfig:
    suspicion_time: float = 0.25
    search_duration: float = 2.5


class GuardFSM:
    """Turns perception (``sees_player``) into a guard state."""

    def __init__(self, config: FSMConfig | None = None) -> None:
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.__init__")

    @property
    def state(self) -> GuardState:
        """Current state."""
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.state")

    @property
    def last_seen(self) -> Position | None:
        """Last tile where the player was seen (or heard)."""
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.last_seen")

    def reset(self) -> None:
        """Back to PATROL with no last-seen tile."""
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.reset")

    def on_heard(self, position: Position) -> None:
        """Investigate a noise: switch to SEARCH at ``position``."""
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.on_heard")

    def on_patrol_reached(self) -> None:
        """Called when a RETURNing guard reaches its patrol route."""
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.on_patrol_reached")

    def update(
        self,
        sees_player: bool,
        player_pos: Position,
        reached_last_seen: bool,
        dt: float,
    ) -> GuardState:
        """Advance the state machine by ``dt`` and return the new state."""
        raise NotImplementedError("TODO(Ahmed Saber): GuardFSM.update")
