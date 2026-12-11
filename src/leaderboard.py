"""Local JSON leaderboard.

Owner: Ahmed Saber (Perception, Content & Presentation)

``data/scores.json`` maps ``level_key -> [entry, ...]``. Entries are sorted by
score (desc) then time (asc) and capped per level.

TODO(Ahmed Saber): implement the method bodies below.
"""

from __future__ import annotations

from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "scores.json"


class Leaderboard:
    def __init__(self, path: str | Path | None = None) -> None:
        """Pick the file path, then :meth:`load`."""
        raise NotImplementedError("TODO(Ahmed Saber): Leaderboard.__init__")

    def load(self) -> None:
        """Read the JSON file; a missing or corrupt file means an empty board."""
        raise NotImplementedError("TODO(Ahmed Saber): Leaderboard.load")

    def save(self) -> None:
        """Write the board back to disk (create parent folders if needed)."""
        raise NotImplementedError("TODO(Ahmed Saber): Leaderboard.save")

    def add(
        self,
        level_key: str,
        name: str,
        score: int,
        time_taken: float,
        loot: int,
        difficulty: str,
    ) -> None:
        """Add an entry, sort, cap at 10 per level, then save."""
        raise NotImplementedError("TODO(Ahmed Saber): Leaderboard.add")

    def top(self, level_key: str, limit: int = 5) -> list[dict]:
        """Best ``limit`` entries for a level."""
        raise NotImplementedError("TODO(Ahmed Saber): Leaderboard.top")

    def best(self, level_key: str) -> dict | None:
        """Best entry for a level, or None."""
        raise NotImplementedError("TODO(Ahmed Saber): Leaderboard.best")
