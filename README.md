# Wanted Escape

لعبة تسلل (stealth maze) لمشروع الذكاء الاصطناعي - EELU (Fall 2026-2027).

**الفكرة باختصار:** أنت هارب جوه متاهة. تجمع الغنيمة (loot) وبعدين توصل للـ EXIT قبل ما الحراس يمسكوك أو الوقت يخلص. الحراس بيدوروا عليك بخوارزميات بحث حقيقية (DFS / BFS / A*).

- **Team:** 3
- **Deadline:** 17/12/2026
- **Language:** Python 3.11+ (Pygame)

> المشروع لسه في البداية: الملفات فيها شكل الدوال (stubs) بس، وكل واحد هيكتب الكود بتاعه بنفسه.

## Team

| Member | GitHub | الجزء |
|---|---|---|
| Abdelrahman Emad | [@AbdelrahmanEmad22](https://github.com/AbdelrahmanEmad22) | Grid + Player + Game loop + Levels loader + A* hint |
| Ahmed Harby | [@0x7aRby](https://github.com/0x7aRby) | Search (BFS/DFS/A*/Greedy) + Guard brain + Benchmark |
| Ahmed Saber | [@AhmedSaber902](https://github.com/AhmedSaber902) | Vision/FOV + FSM + Levels content + UI + Leaderboard |

### Abdelrahman Emad
- `src/grid.py`: `Grid.__init__`, `from_rows`, `in_bounds`, `char_at`, `is_walkable`, `neighbors`, `floor_tiles`, `set_danger`, `add_danger`, `danger_at`, `clear_danger`, `cost_of`, `copy`, `to_rows`
- `src/entities.py`: `Player.reset`, `Player.tick`, `Player.try_move`
- `src/level_loader.py`: `load_level`, `list_levels` (+ validation helpers)
- `src/game.py`: `Game.__init__`, `run`, `handle_events`, `start_level`, `update`, `_move_player`, `_finish`, `_record_frame`, `draw`, `_toggle_replay`, `_update_replay`, `_compute_hint`
- `src/ui/render.py`: كل دوال الرسم (`WorldRenderer.*`)
- `src/ai/safe_path.py`: `build_danger_map`, `find_safe_route`, `suggest_route`
- Tests: `tests/test_grid.py`, `tests/test_levels.py`

### Ahmed Harby
- `src/ai/search.py`: `bfs`, `dfs`, `a_star`, `greedy_best_first`, `heuristic_manhattan`, `heuristic_euclidean`, `reconstruct_path`, `search_by_name`, `_entry_cost`, `_path_cost`
- `src/ai/metrics.py`: `SearchResult.length`, `SearchResult.summary`
- `src/ai/guard_brain.py`: `GuardBrain.*`
- `src/entities.py`: `Guard.reset`, `Guard.render_position`, `Guard.tile_center`
- `tools/benchmark.py`: `run_benchmark`, `save_csv`, `plot_charts`, `print_table`
- Tests: `tests/test_search.py`

### Ahmed Saber
- `src/ai/vision.py`: `bresenham`, `has_line_of_sight`, `in_field_of_view`, `can_see`, `visible_tiles`, `cone_points`, `tile_distance`, `facing_vector`, `hearing_radius`, `direction_to_facing`
- `src/ai/fsm.py`: `GuardFSM.update`, `on_heard`, `on_patrol_reached`, `reset`
- `src/ai/maze_gen.py`: `generate_maze`
- `src/leaderboard.py`: `Leaderboard.load/save/add/top/best`
- `src/ui/hud.py`, `src/ui/menus.py`
- `data/levels/*.json`
- Tests: `tests/test_vision.py`, `tests/test_fsm.py`, `tests/test_leaderboard.py`

## Game rules

- جمع كل الـ loot وبعدين ادخل الـ EXIT عشان تكسب.
- الحارس بيعمل: Patrol -> Chase -> Search -> Return.
- لو الحارس مسكك أو الوقت خلص = خسارة.
- مستوى الصعوبة بيغير سلوك الحارس:

| Difficulty | خوارزمية الحارس | Speed | Vision | FOV |
|---|---|---:|---:|---:|
| Easy | DFS | 1.5 | 4.0 | 75° |
| Normal | BFS | 2.2 | 5.5 | 100° |
| Hard | A* | 3.0 | 7.0 | 120° |

## How to run

```bash
git clone https://github.com/AbdelrahmanEmad22/wanted-escape.git
cd wanted-escape

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS

pip install -r requirements.txt
python main.py
```

> ملحوظة: اللعبة مش هتشتغل غير لما الأجزاء تتكتب. دلوقتي تقدر تشغل التستات بتاعت جزءك بس.

## Controls

| Key | Action |
|---|---|
| WASD / Arrows | Move |
| F1 | Debug overlay (paths / vision) - off by default |
| F2 | Replay |
| F3 | Safe path hint (A*) |
| R | Restart |
| Esc | Pause / Back |
| Enter | Confirm |

## Build order (نمشي بالترتيب)

1. **Abdelrahman**: `grid.py` + `tests/test_grid.py`
2. **Harby**: `search.py` + `metrics.py` + `tests/test_search.py`
3. **Saber**: `vision.py` + `fsm.py` + tests
4. **Abdelrahman/Harby**: `entities.py`
5. **Harby**: `guard_brain.py`
6. **Abdelrahman/Saber**: `level_loader.py` + level JSON files
7. **Abdelrahman**: `safe_path.py` (F3 hint)
8. **Abdelrahman/Saber**: `game.py` + UI + leaderboard
9. **Harby + team**: benchmark + tests + final check

## Important rules

- الإحداثيات: `(x, y)` = (column, row). يعني `rows[y][x]`.
- الاتجاهات ثابتة: `[(0,-1), (1,0), (0,1), (-1,0)]` (up, right, down, left).
- رموز الخريطة: `#` Wall, `.` Floor, `P` Player, `E` Exit, `L` Loot, `G` Guard.
- كل واحد يكتب الكود بتاعه بنفسه ويقدر يشرحه.
- لو حد محتاج يغير function مش بتاعته، يتكلم مع صاحبها الأول.
- ممنوع copy-paste من النت أو من بعض من غير فهم.

## Tests / Benchmark

```bash
python -m pytest
python -m tools.benchmark --level data/levels/level1.json --pairs 25
```

## Libraries

- **Pygame**: graphics/input
- **Matplotlib**: benchmark charts
- **Pytest**: tests
