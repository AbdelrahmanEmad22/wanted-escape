# 🚨 Wanted Escape

> A stealth maze-escape game where **you** are the wanted fugitive. Collect the loot,
> dodge the guards, and reach the exit. The guards hunt you with **real search
> algorithms** (BFS, DFS, A\*), and you can watch every decision in the debug overlay.

**Course:** EELU Artificial Intelligence Project — Fall 2026-2027
**Team size:** 3 &nbsp;•&nbsp; **Deadline:** 17 / 12 / 2026
**Stack:** Python 3.11+ · Pygame · Matplotlib · Pytest

> 🚧 **Status: build in progress.** This repository starts as **interface stubs only**.
> Every algorithm, game rule, level and test is written by the member who owns it.
> The body of each function is a `TODO` — replace it with your own code.

---

## 👥 Team & ownership

| Member | GitHub | Module | What they build (and defend in the oral exam) |
|---|---|---|---|
| **Abdelrahman Emad** | [@AbdelrahmanEmad22](https://github.com/AbdelrahmanEmad22) | **World & Player AI** | Grid, player, game loop, level loader, **danger-weighted A\*** hint |
| **Ahmed Harby** | — | **Search & Guard Navigation** | **BFS / DFS / A\* / Greedy**, guard brain, benchmark |
| **Ahmed Saber** | — | **Perception, Content & Presentation** | **Line-of-sight / FOV**, guard **FSM**, levels, HUD/menus, leaderboard |

> Rule: **you write the code you own.** A teammate may review and open a PR, but the
> owner types, explains and can change their own functions.

### 1️⃣ Abdelrahman Emad — World & Player AI

| File | Functions |
|---|---|
| `src/grid.py` | `Grid.__init__`, `from_rows`, `in_bounds`, `char_at`, `is_walkable`, `neighbors`, `floor_tiles`, `set_danger`, `add_danger`, `danger_at`, `clear_danger`, `cost_of`, `copy`, `to_rows` |
| `src/entities.py` | `Player.reset`, `tick`, `try_move` |
| `src/level_loader.py` | `load_level`, `list_levels` (+ validation helpers) |
| `src/game.py` | `Game.__init__`, `run`, `handle_events`, `start_level`, `update`, `_move_player`, `_finish`, `_record_frame`, `draw`, `_toggle_replay`, `_update_replay`, `_compute_hint` |
| `src/ui/render.py` | `WorldRenderer.__init__`, `compute_offset`, `world_to_screen`, `tile_rect`, `draw`, `_draw_tiles`, `_draw_exit`, `_draw_loot`, `_draw_vision`, `_draw_player`, `_draw_guard` |
| `src/ai/safe_path.py` | `build_danger_map`, `find_safe_route`, `suggest_route` |
| `tests/` | `test_grid.py`, `test_levels.py` |

### 2️⃣ Ahmed Harby — Search & Guard Navigation

| File | Functions |
|---|---|
| `src/ai/search.py` | `bfs`, `dfs`, `a_star`, `greedy_best_first`, `heuristic_manhattan`, `heuristic_euclidean`, `reconstruct_path`, `search_by_name`, `_entry_cost`, `_path_cost` |
| `src/ai/metrics.py` | `SearchResult.length`, `SearchResult.summary` |
| `src/ai/guard_brain.py` | `GuardBrain.__init__`, `reset`, `update`, `_choose_target`, `_reached_last_seen`, `_should_replan`, `_plan`, `_advance`, `_face_towards`, `_on_tile_reached` |
| `src/entities.py` | `Guard.reset`, `render_position`, `tile_center` |
| `tools/benchmark.py` | `run_benchmark`, `save_csv`, `plot_charts`, `print_table` |
| `tests/` | `test_search.py` |

### 3️⃣ Ahmed Saber — Perception, Content & Presentation

| File | Functions |
|---|---|
| `src/ai/vision.py` | `bresenham`, `has_line_of_sight`, `in_field_of_view`, `can_see`, `visible_tiles`, `cone_points`, `tile_distance`, `facing_vector`, `hearing_radius`, `direction_to_facing` |
| `src/ai/fsm.py` | `GuardState`, `GuardFSM.update`, `on_heard`, `on_patrol_reached`, `reset` |
| `src/ai/maze_gen.py` | `generate_maze` |
| `src/leaderboard.py` | `Leaderboard.load`, `save`, `add`, `top`, `best` |
| `src/ui/hud.py` | `HUD.__init__`, `draw_top_bar`, `draw_debug`, `draw_pause`, `draw_end`, `draw_hint`, `draw_leaderboard`, `draw_replay_bar` |
| `src/ui/menus.py` | `Menu.*`, `build_main_menu`, `build_pause_menu`, `build_settings_menu` |
| `data/levels/*.json`, `tools/generate_levels.py` | level content + generator |
| `tests/` | `test_vision.py`, `test_fsm.py`, `test_leaderboard.py` |

### 🤝 Shared

- `src/config.py` — tuning constants (agree before changing).
- `README.md` — each member updates their own section.
- `src/game.py` — integration is Abdelrahman's; PRs reviewed by one other member.

---

## 🎮 Gameplay & rules

- Collect **all loot**, then reach the **EXIT**.
- Guards patrol, see you through a **vision cone + line of sight**, chase, search your
  last known position, then return to patrol.
- Win by escaping; lose if caught (guard within catch radius) or the timer reaches zero.
- Difficulty changes speed, vision, reaction time and **the search algorithm**:

| Difficulty | Guard algorithm | Speed | Vision | FOV |
|---|---|---:|---:|---:|
| **Easy** | **DFS** | 1.5 | 4.0 | 75° |
| **Normal** | **BFS** | 2.2 | 5.5 | 100° |
| **Hard** | **A\*** | 3.0 | 7.0 | 120° |

Scoring (target): `1000 + 250 × loot + 10 × time_left − 100 × times_spotted`, multiplied
by the difficulty factor (easy 1.0 / normal 1.25 / hard 1.6), never below zero.

---

## 🧠 Algorithms

| Algorithm | Idea | Optimal? | Time | Used by |
|---|---|---|---|---|
| **BFS** | FIFO queue, explore level by level | ✅ (unit cost) | `O(V + E)` | Normal guards |
| **DFS** | LIFO stack, go deep first | ❌ | `O(V + E)` | Easy guards |
| **A\*** | priority queue with `f = g + h` | ✅ (admissible `h`) | `O(E log V)` | Hard guards, player hint |
| **Greedy** | priority queue with `h` only | ❌ | `O(E log V)` worst | Benchmark only |

- `h` = **Manhattan distance**; admissible on a 4-connected grid because every step costs ≥ 1.
- **Two cost functions, one A\***: guards use cost `1.0`; the player hint (F3) uses
  `1.0 + danger × 3.0`, so the same algorithm returns a *safer* (possibly longer) route.
- **DFS on Easy is intentional**: its paths are much longer, so Easy guards look "dumb".
  The benchmark (`python -m tools.benchmark`) is what proves it with numbers.

---

## 📐 Interface contract (must not change silently)

Everything uses `Position = tuple[int, int]` = **(x, y)** where `x` = column, `y` = row.
`Grid.rows[y][x]` is the tile.

Directions are fixed for deterministic results:

```python
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]   # up, right, down, left
```

Map characters: `#` wall · `.` floor · `P` player · `E` exit · `L` loot · `G` guard.
`P/G/L` become floor after loading; `E` stays.

Key signatures (the stubs in `src/` are the full contract):

```python
# src/ai/search.py  (Ahmed Harby)
bfs(grid, start, goal) -> SearchResult
dfs(grid, start, goal) -> SearchResult
a_star(grid, start, goal, cost_fn=None, heuristic=heuristic_manhattan) -> SearchResult
greedy_best_first(grid, start, goal, heuristic=heuristic_manhattan) -> SearchResult
search_by_name(name, grid, start, goal) -> SearchResult

# src/ai/vision.py  (Ahmed Saber)
can_see(grid, origin, facing, target, vision_range, fov_degrees) -> bool
visible_tiles(grid, origin, facing, vision_range, fov_degrees) -> set[Position]

# src/ai/fsm.py  (Ahmed Saber)
GuardFSM.update(sees_player, player_pos, reached_last_seen, dt) -> GuardState

# src/grid.py  (Abdelrahman)
Grid.is_walkable(pos) -> bool
Grid.neighbors(pos) -> list[Position]
Grid.cost_of(pos) -> float          # 1.0 + danger * danger_weight

# src/ai/safe_path.py  (Abdelrahman)
suggest_route(grid, player_pos, goal, guards, vision_range, fov_degrees) -> (SearchResult, dict)
```

If you must change a signature: update the stub, update this section, and say so in the PR.

---

## 🧭 Build order (follow the dependencies)

| Step | Owner | Build | Checkpoint |
|---:|---|---|---|
| 0 | all | clone, venv, `pip install -r requirements.txt`, branches | — |
| 1 | Abdelrahman | `src/grid.py` | `python -m pytest tests/test_grid.py` |
| 2 | Ahmed Harby | `src/ai/metrics.py` + `src/ai/search.py` | `python -m pytest tests/test_search.py` |
| 3 | Ahmed Saber | `src/ai/vision.py` + `src/ai/fsm.py` | `python -m pytest tests/test_vision.py tests/test_fsm.py` |
| 4 | Abdelrahman / Harby | `src/entities.py` (Player / Guard) | imports + small pytest |
| 5 | Ahmed Harby | `src/ai/guard_brain.py` | guard follows a path on a test grid |
| 6 | Abdelrahman / Saber | `src/level_loader.py` + `data/levels/*.json` | `python -m pytest tests/test_levels.py` |
| 7 | Abdelrahman | `src/ai/safe_path.py` (F3 hint) | A\* avoids high-danger tiles |
| 8 | Abdelrahman | `src/game.py` (loop, states, scoring) | `python -m tools.smoke_test` |
| 9 | Abdelrahman / Saber | `src/ui/*`, `src/leaderboard.py` | every screen draws |
| 10 | Harby / Saber | `tools/benchmark.py`, remaining tests | `python -m pytest` green |
| 11 | all | playtest, docs, package | `python main.py` playable |

Write the test for your own module **before or while** implementing it.

---

## 🎮 Controls

| Key | Action |
|---|---|
| `WASD` / arrows | Move |
| `F1` | Debug overlay (paths, cones, node counts) — **OFF by default** |
| `F2` | Replay the last ~30 seconds (discussion only) |
| `F3` | Danger-aware A\* hint route |
| `R` | Restart level |
| `Esc` | Pause / back |
| `Enter` | Confirm / next level |

---

## 🚀 Run

```bash
git clone https://github.com/AbdelrahmanEmad22/wanted-escape.git
cd wanted-escape

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS

pip install -r requirements.txt
python main.py
```

Tests and benchmark:

```bash
python -m pytest
python -m tools.benchmark --level data/levels/level1.json --pairs 25
```

> `main.py` will not run until the modules are implemented — that is expected while the
> build is in progress. Use the per-step checkpoints above.

---

## 🗂 Structure

```
wanted-escape/
├── main.py
├── data/levels/                # level JSON files
├── src/
│   ├── config.py               # shared constants + difficulty profiles (done)
│   ├── grid.py · entities.py · level_loader.py · game.py · leaderboard.py
│   ├── ai/                     # metrics · search · vision · fsm · guard_brain · safe_path · maze_gen
│   └── ui/                     # render · hud · menus
├── tools/                      # benchmark · generate_levels · smoke_test
├── tests/                      # pytest
└── requirements.txt
```

---

## 🧪 Testing

- Unit tests per module (pytest, no window needed).
- A headless integration test (`python -m tools.smoke_test`) that boots the game, draws
  every screen, and checks win/lose.
- A manual checklist: all levels on all difficulties, F1/F2/F3, pause/restart/leaderboard.

Target before submission:

```
python -m pytest            # all green
python -m tools.smoke_test  # SMOKE OK: 3 levels
python main.py              # playable
```

---

## 📦 Libraries

| Library | Why |
|---|---|
| **Pygame** | Window, rendering, input |
| **Matplotlib** | Benchmark charts |
| **Pytest** | Automated tests |

No game engine and no external art assets — everything is drawn from primitives so every
line is explainable in the oral exam.

---

## 🎓 Academic integrity

- This repository contains **interface stubs only**; all implementations are written by the
  named owner of each module.
- Git history should show each member committing their own files.
- External libraries are listed above and in the report.

---

## 🇪🇬 ملخص عربي

**Wanted Escape** لعبة تسلل: تجمع الغنيمة وتوصل للخروج قبل الحراس.
الحراس بيستخدموا خوارزميات بحث حقيقية (DFS سهل / BFS متوسط / A\* صعب).

**التقسيم — كل واحد يكتب الجزء بتاعه بنفسه:**
- **عبدالرحمن:** الـ Grid + اللاعب + حلقة اللعبة + المراحل + A\* للاعب.
- **أحمد حربي:** BFS/DFS/A\*/Greedy + ملاحة الحراس + المقارنة.
- **أحمد صابر:** الرؤية (LOS/FOV) + الـ FSM + المراحل + الواجهة + الـ Leaderboard.

**طريقة الشغل:** امشي على جدول `Build order` بالترتيب، واكتب التست بتاعك قبل الكود.
**ممنوع** حد يعدّل functions مش بتاعته من غير PR ومراجعة.
