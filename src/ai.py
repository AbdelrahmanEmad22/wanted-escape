from collections import deque
import heapq
import random


def bfs(start, goal, world):
    if start == goal:
        return [start]
    queue = deque([start])
    came_from = {start: None}
    while queue:
        current = queue.popleft()
        for nxt in world.neighbors(current):
            if nxt in came_from:
                continue
            came_from[nxt] = current
            if nxt == goal:
                return rebuild_path(came_from, start, goal)
            queue.append(nxt)
    return []


def dfs(start, goal, world, limit=600):
    if start == goal:
        return [start]
    stack = [start]
    came_from = {start: None}
    visited = set([start])
    steps = 0
    while stack and steps < limit:
        current = stack.pop()
        steps += 1
        neighbors = world.neighbors(current)
        random.shuffle(neighbors)
        for nxt in neighbors:
            if nxt in visited:
                continue
            visited.add(nxt)
            came_from[nxt] = current
            if nxt == goal:
                return rebuild_path(came_from, start, goal)
            stack.append(nxt)
    return []


def astar(start, goal, world):
    if start == goal:
        return [start]
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {start: None}
    g_score = {start: 0}
    while open_set:
        _, current = heapq.heappop(open_set)
        if current == goal:
            return rebuild_path(came_from, start, goal)
        for nxt in world.neighbors(current):
            new_g = g_score[current] + 1
            if new_g < g_score.get(nxt, 999999):
                g_score[nxt] = new_g
                f = new_g + manhattan(nxt, goal)
                heapq.heappush(open_set, (f, nxt))
                came_from[nxt] = current
    return []


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def rebuild_path(came_from, start, goal):
    if goal not in came_from:
        return []
    node = goal
    path = []
    while node is not None:
        path.append(node)
        node = came_from[node]
    path.reverse()
    return path


def find_path(algo, start, goal, world):
    name = (algo or "BFS").upper()
    if name == "DFS":
        return dfs(start, goal, world)
    if name in ("ASTAR", "A*", "A_STAR"):
        return astar(start, goal, world)
    return bfs(start, goal, world)


def has_line_of_sight(world, a, b):
    if a[0] == b[0]:
        step = 1 if b[1] > a[1] else -1
        for y in range(a[1] + step, b[1], step):
            if not world.walkable((a[0], y)):
                return False
        return True
    if a[1] == b[1]:
        step = 1 if b[0] > a[0] else -1
        for x in range(a[0] + step, b[0], step):
            if not world.walkable((x, a[1])):
                return False
        return True
    return False


def choose_target(police, player, world, all_police):
    dist = manhattan(police.pos, player.pos)
    chasing = dist <= 8 or has_line_of_sight(world, police.pos, player.pos)

    if chasing:
        options = world.neighbors(player.pos)
        if options:
            def score(tile):
                if not all_police:
                    return manhattan(police.pos, tile)
                other = min(manhattan(p.pos, tile) for p in all_police if p is not police) if len(all_police) > 1 else 0
                return manhattan(police.pos, tile) - (other * 0.5)
            options.sort(key=score)
            if dist <= 2 or len(options) == 1:
                return player.pos, True
            my_d = manhattan(police.pos, player.pos)
            closest = min(manhattan(p.pos, player.pos) for p in all_police)
            if my_d == closest:
                return player.pos, True
            return options[0], True

    return player.pos, False


def update_police(police, player, world, all_police):
    dist = manhattan(police.pos, player.pos)
    target, chasing = choose_target(police, player, world, all_police)
    police.alert = chasing
    police.state = "CHASE" if chasing else "PATROL"

    should_plan = (not police.path) or chasing or (police.move_timer % 2 == 0)
    if should_plan:
        algo = police.algo
        if chasing and algo.upper() in ("BFS", "ASTAR", "A*", "A_STAR"):
            algo = "ASTAR"
        police.current_algo = algo
        path = find_path(algo, police.pos, target, world)
        if (not path or len(path) < 2) and target != player.pos:
            path = find_path(algo, police.pos, player.pos, world)
        police.path = path

    speed = police.speed_for(dist, chasing)
    police.move_timer += 1
    if police.move_timer < speed:
        return
    police.move_timer = 0

    if police.path and len(police.path) > 1:
        nxt = police.path[1]
        occupied = {p.pos for p in all_police if p is not police}
        if nxt in occupied:
            alts = []
            for n in world.neighbors(police.pos):
                if n in occupied:
                    continue
                p = find_path(police.current_algo, n, target, world)
                if p:
                    alts.append((len(p), n))
            if alts:
                alts.sort()
                nxt = alts[0][1]
            else:
                nxt = None
        if nxt is not None:
            police.pos = nxt
            police.path = police.path[1:]
    else:
        options = world.neighbors(police.pos)
        if options:
            occupied = {p.pos for p in all_police if p is not police}
            options.sort(key=lambda n: manhattan(n, target))
            for n in options:
                if n not in occupied:
                    police.pos = n
                    break
