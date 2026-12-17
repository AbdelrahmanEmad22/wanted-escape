# Wanted Escape

Stealth maze-escape game for the EELU AI project (Fall 2026-2027).

## Idea
You play as a thief inside a maze. Collect all money bags, then reach the exit without getting caught by the police.

## Features
- Grid-based maze movement (4 directions)
- 6 levels with increasing difficulty
- Loot collection system (money bags)
- Exit opens after collecting all required loot
- Police enemies with AI pathfinding (BFS / DFS / A*)
- Simple game states: menu, playing, win, lose

## Team

| Member | GitHub | Role |
|---|---|---|
| Abdelrahman Emad | [@AbdelrahmanEmad22](https://github.com/AbdelrahmanEmad22) | Game loop, input, rendering, game states, AI-info overlay (`main.py`, `src/game.py`) |
| Ahmed Harby | [@0x7aRby](https://github.com/0x7aRby) | Search algorithms, police AI, live AI state (`src/ai.py`) |
| Ahmed Saber | [@AhmedSaber902](https://github.com/AhmedSaber902) | World/levels/entities/assets loading (`src/world.py`, `data/levels/`, `assets/`) |

## Algorithms (AI)
- **BFS**: used for shortest-path style chasing behavior.
- **DFS**: used as an alternative search behavior.
- **A\***: used for heuristic-based chasing (Manhattan distance), with frequent replanning.

Police behavior also includes simple difficulty scaling:
- more police in later levels
- faster chase when close / alerted
- basic cutoff behavior (not only direct chasing)

Press `M` during the game to show the current algorithm and state (`PATROL` / `CHASE`) above each police.

## Requirements
- Python 3.11+
- Pygame

## Run

```bash
git clone https://github.com/AbdelrahmanEmad22/wanted-escape.git
cd wanted-escape
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Controls
- Move: Arrow Keys or WASD (hold to keep moving)
- Restart level: `R`
- Start / Next level: `Enter`
- Show / hide AI info above police: `M`
- Quit: `Esc`

## How to Play
1. Start the game.
2. Move through the maze and collect all money bags.
3. After all bags are collected, go to the exit tile.
4. Avoid police. If a police catches you, you lose the level.

## Levels
- `data/levels/level1.json` to `data/levels/level6.json`
- Loot count increases by level (starts at 7)
- Police count/behavior becomes harder in later levels

## Project Structure

```text
wanted-escape/
+-- assets/
|   +-- thief.png
|   +-- police.png
|   +-- money.png
|   +-- wall.png
|   +-- floor.png
|   +-- exit.png
+-- data/
|   +-- levels/
|       +-- level1.json ... level6.json
+-- src/
|   +-- __init__.py
|   +-- game.py      # Abdelrahman
|   +-- ai.py        # Harby
|   +-- world.py     # Saber
+-- main.py
+-- requirements.txt
+-- README.md
+-- Wanted-Escape-Documentation.pdf
+-- Wanted-Escape-Documentation-AR.pdf
+-- Wanted-Escape-Presentation.pptx
```

## Notes
- Coordinates use `(x, y)` format (column, row).
- Levels are stored as JSON maps and the game auto-fits tile size to the window.
- Documentation: `Wanted-Escape-Documentation.pdf` (English) and `Wanted-Escape-Documentation-AR.pdf` (Arabic).
- Presentation: `Wanted-Escape-Presentation.pptx` (11 slides).
