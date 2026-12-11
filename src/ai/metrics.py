"""Search result container shared by every algorithm.

Owner: Ahmed Harby (Search & Guard Navigation)

Every search function returns a ``SearchResult`` so the game, the debug overlay
and the benchmark can read the same fields.

TODO(Ahmed Harby): implement ``length`` and ``summary``.
"""

from __future__ import annotations

from dataclasses import dataclass, field

Position = tuple[int, int]


@dataclass
class SearchResult:
    algorithm: str
    found: bool
    path: list[Position] = field(default_factory=list)
    nodes_expanded: int = 0
    cost: float = 0.0
    elapsed_ms: float = 0.0

    @property
    def length(self) -> int:
        """Number of moves (0 for a missing or single-tile path)."""
        raise NotImplementedError("TODO(Ahmed Harby): SearchResult.length")

    def summary(self) -> str:
        """One-line, human readable summary used by the debug overlay / benchmark."""
        raise NotImplementedError("TODO(Ahmed Harby): SearchResult.summary")
