"""DFS maze generator (content tool).

Owner: Ahmed Saber (Perception, Content & Presentation)

Recursive-backtracker on odd cells, then remove some walls (``loop_chance``) so
the maze has loops instead of only dead ends.

TODO(Ahmed Saber): implement ``generate_maze``.
"""

from __future__ import annotations


def generate_maze(
    width: int,
    height: int,
    seed: int | None = None,
    loop_chance: float = 0.15,
) -> list[str]:
    """Return ``height`` strings of width ``width`` made of ``#`` and ``.``.

    ``width`` and ``height`` should end up odd-ish so the maze has walls on the
    border. Use ``random.Random(seed)`` for reproducibility.
    """
    raise NotImplementedError("TODO(Ahmed Saber): generate_maze")
