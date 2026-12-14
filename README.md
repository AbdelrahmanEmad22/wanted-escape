# Wanted Escape

لعبة تسلل (stealth maze) لمشروع الذكاء الاصطناعي - EELU (Fall 2026-2027).

**الفكرة:** أنت هارب جوه متاهة. تجمع الـ loot وبعدين توصل للـ EXIT قبل ما الحراس يمسكوك أو الوقت يخلص. الحراس بيستخدموا DFS / BFS / A*.

- **Deadline:** 17/12/2026
- **Language:** Python 3.11+ (Pygame)

> الملفات فيها stubs (أسماء الدوال + TODO) بس. كل واحد يكتب الجزء بتاعه بنفسه.

## Team

| Member | GitHub | الجزء |
|---|---|---|
| Abdelrahman Emad | [@AbdelrahmanEmad22](https://github.com/AbdelrahmanEmad22) | Grid + Player + Game loop + Render |
| Ahmed Harby | [@0x7aRby](https://github.com/0x7aRby) | Search (BFS/DFS/A*/Greedy) + Guard brain |
| Ahmed Saber | [@AhmedSaber902](https://github.com/AhmedSaber902) | Vision/FOV + FSM + UI + Levels |

### Abdelrahman Emad
- `src/grid.py` (Grid)
- `src/entities.py` (Player)
- `src/game.py` (Game loop)
- `src/render.py` (drawing)
- `tests/test_grid.py`

### Ahmed Harby
- `src/search.py` (BFS / DFS / A* / Greedy + SearchResult)
- `src/guard_brain.py` (guard movement + replanning)
- `src/entities.py` (Guard movement helpers)
- `tests/test_search.py`

### Ahmed Saber
- `src/vision.py` (LOS/FOV + GuardFSM)
- `src/ui.py` (HUD/Menu)
- `src/level_loader.py` (load/validate levels) + `data/levels/*.json`
- `tests/test_vision.py`

## Rules

- جمع كل الـ loot ثم ادخل الـ EXIT = win.
- الحارس يمسكك أو الوقت يخلص = lose.
- الصعوبة:
  - Easy: DFS
  - Normal: BFS
  - Hard: A*

## Run

```bash
git clone https://github.com/AbdelrahmanEmad22/wanted-escape.git
cd wanted-escape
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

اللعبة هتشتغل لما الأجزاء الأساسية تتكتب. دلوقتي شغّل التست بتاع جزءك.

## Controls

- Move: WASD / Arrows
- Debug: F1
- Restart: R
- Pause/Back: Esc
- Confirm: Enter

## Build order (بسيط)

1. **Abdelrahman**: `src/grid.py` + `tests/test_grid.py`
2. **Harby**: `src/search.py` + `tests/test_search.py`
3. **Saber**: `src/vision.py` + `tests/test_vision.py`
4. **Saber**: `level_loader.py` + level JSON
5. **Harby**: `guard_brain.py` (+ Guard helpers in `entities.py`)
6. **Abdelrahman/Saber**: `game.py` + `render.py` + `ui.py`

## Notes

- الإحداثيات `(x, y)` = (column, row) => `rows[y][x]`
- الاتجاهات: up, right, down, left = `[(0,-1),(1,0),(0,1),(-1,0)]`
- رموز الخريطة: `# . P E L G`
- كل واحد يكتب كوده بنفسه ويقدر يشرحه.
