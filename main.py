"""Wanted Escape — entry point.

Owner: Abdelrahman Emad (World & Player AI)

Run from the repository root:

    python main.py
"""

from __future__ import annotations

from src.game import Game


def main() -> None:
    Game().run()


if __name__ == "__main__":
    main()
