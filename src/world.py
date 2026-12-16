# src/world.py
# Ahmed Saber: levels, world grid, entities, assets
import json
import os
import re
import pygame

TILE = 24

def load_image(path, size=None):
    try:
        img = pygame.image.load(path).convert_alpha()
        if size:
            img = pygame.transform.smoothscale(img, size)
        return img
    except Exception:
        return None

class World:
    def __init__(self, level_data, level_index, total_levels):
        self.name = level_data.get("name", f"Level {level_index + 1}")
        self.level_index = level_index
        self.total_levels = total_levels
        self.rows = level_data["rows"]
        self.height = len(self.rows)
        self.width = len(self.rows[0])
        self.player_start = (level_data["player"]["x"], level_data["player"]["y"])
        self.exit_pos = (level_data["exit"]["x"], level_data["exit"]["y"])
        self.loot = {(item["x"], item["y"]) for item in level_data.get("loot", [])}
        self.total_loot = len(self.loot)
        self.police_starts = []
        algos = ["DFS", "BFS", "ASTAR", "BFS"]
        for i, p in enumerate(level_data.get("police", [])):
            algo = p.get("algo", algos[i % len(algos)])
            self.police_starts.append({"pos": (p["x"], p["y"]), "algo": algo})

    def in_bounds(self, pos):
        x, y = pos
        return 0 <= x < self.width and 0 <= y < self.height

    def walkable(self, pos):
        x, y = pos
        return self.in_bounds(pos) and self.rows[y][x] != "#"

    def neighbors(self, pos):
        x, y = pos
        result = []
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nxt = (x + dx, y + dy)
            if self.walkable(nxt):
                result.append(nxt)
        return result


class Player:
    def __init__(self, pos):
        self.pos = pos
        self.collected = 0

    def move(self, direction, world):
        dx, dy = direction
        nxt = (self.pos[0] + dx, self.pos[1] + dy)
        if world.walkable(nxt):
            self.pos = nxt
            return True
        return False


class Police:
    def __init__(self, pos, algo):
        self.pos = pos
        self.algo = algo
        self.path = []
        self.alert = False
        self.respawn = pos
        self.move_delay = 14  # frames
        self.move_timer = 0

    def speed_for(self, dist, chasing):
        # faster when close or chasing
        if chasing and dist <= 4:
            return 6
        if chasing:
            return 9
        if dist <= 5:
            return 10
        return 14


def load_levels(folder):
    files = []
    for name in os.listdir(folder):
        if name.lower().endswith(".json"):
            files.append(name)
    def level_number(name):
        nums = re.findall(r"\d+", name)
        return int(nums[-1]) if nums else 0
    files.sort(key=lambda name: (level_number(name), name))
    levels = []
    for name in files:
        path = os.path.join(folder, name)
        with open(path, "r", encoding="utf-8-sig") as f:
            levels.append(json.load(f))
    return levels


def load_assets(tile_size=TILE):
    assets = {}
    size = (tile_size, tile_size)
    assets["thief"] = load_image("assets/thief.png", size)
    assets["police"] = load_image("assets/police.png", size)
    assets["money"] = load_image("assets/money.png", size)
    assets["wall"] = load_image("assets/wall.png", size)
    assets["floor"] = load_image("assets/floor.png", size)
    assets["exit"] = load_image("assets/exit.png", size)
    return assets
