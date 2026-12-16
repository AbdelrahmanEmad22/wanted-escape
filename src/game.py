import os
import pygame
from .world import World, Player, Police, load_levels, load_assets, TILE
from .ai import update_police, manhattan

WIDTH = 960
HEIGHT = 900
FPS = 60

STATE_MENU = "menu"
STATE_PLAY = "play"
STATE_WIN = "win"
STATE_LOSE = "lose"
STATE_ALL_DONE = "all_done"

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Wanted Escape")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 22)
        self.big_font = pygame.font.SysFont("consolas", 42)
        self.small_font = pygame.font.SysFont("consolas", 18)

        base = os.path.dirname(os.path.dirname(__file__))
        level_dir = os.path.join(base, "data", "levels")
        self.level_data = load_levels(level_dir)
        if not self.level_data:
            raise RuntimeError("No level files found in data/levels")

        old = os.getcwd()
        os.chdir(base)
        self.assets = load_assets()
        os.chdir(old)

        self.level_index = 0
        self.state = STATE_MENU
        self.message = "Press ENTER to start"
        self.move_delay = 8
        self.move_timer = 0
        self.held_dir = None
        self.load_level(self.level_index)
        self.state = STATE_MENU
        self.message = "Press ENTER to start"

    def load_level(self, index):
        data = self.level_data[index]
        self.world = World(data, index, len(self.level_data))
        self.player = Player(self.world.player_start)
        self.police = [Police(p["pos"], p["algo"]) for p in self.world.police_starts]
        self.state = STATE_PLAY
        self.message = "Collect all money bags, then go to EXIT"
        self.held_dir = None
        self.move_timer = 0

    def reset_level(self):
        self.load_level(self.level_index)

    def next_level(self):
        if self.level_index + 1 < len(self.level_data):
            self.level_index += 1
            self.load_level(self.level_index)
        else:
            self.state = STATE_ALL_DONE

    def get_direction_from_key(self, key):
        if key in (pygame.K_UP, pygame.K_w):
            return (0, -1)
        if key in (pygame.K_DOWN, pygame.K_s):
            return (0, 1)
        if key in (pygame.K_LEFT, pygame.K_a):
            return (-1, 0)
        if key in (pygame.K_RIGHT, pygame.K_d):
            return (1, 0)
        return None

    def handle_play_input(self, key):
        direction = self.get_direction_from_key(key)
        if direction is None:
            return
        self.held_dir = direction
        self.move_timer = 0
        self.move_player(direction)

    def handle_key_release(self, key):
        direction = self.get_direction_from_key(key)
        if direction is not None and direction == self.held_dir:
            self.held_dir = None

    def move_player(self, direction):
        if self.state != STATE_PLAY:
            return

        self.player.move(direction, self.world)

        if self.player.pos in self.world.loot:
            self.world.loot.remove(self.player.pos)
            self.player.collected += 1

       
        for p in self.police:
            if p.pos == self.player.pos:
                self.state = STATE_LOSE
                self.message = "Caught! Press R to retry"
                return

        if not self.world.loot and self.player.pos == self.world.exit_pos:
            if self.level_index + 1 < len(self.level_data):
                self.state = STATE_WIN
                self.message = "Level clear! Press ENTER for next level"
            else:
                self.state = STATE_ALL_DONE
                self.message = "You escaped with all the money!"

    def update(self):
        if self.state != STATE_PLAY:
            return

        if self.held_dir is not None:
            self.move_timer += 1
            if self.move_timer >= self.move_delay:
                self.move_timer = 0
                self.move_player(self.held_dir)
                if self.state != STATE_PLAY:
                    return

        for p in self.police:
            update_police(p, self.player, self.world, self.police)

        for p in self.police:
            if p.pos == self.player.pos:
                self.state = STATE_LOSE
                self.message = "Caught! Press R to retry"
                return

        # win condition
        if not self.world.loot and self.player.pos == self.world.exit_pos:
            if self.level_index + 1 < len(self.level_data):
                self.state = STATE_WIN
                self.message = "Level clear! Press ENTER for next level"
            else:
                self.state = STATE_ALL_DONE
                self.message = "You escaped with all the money!"

    def draw_tile(self, surface, img, color, rect):
        if img:
            surface.blit(img, rect)
        else:
            pygame.draw.rect(surface, color, rect)

    def draw_world(self):
        world = self.world
        map_w = world.width * TILE
        map_h = world.height * TILE
        offset_x = (WIDTH - map_w) // 2
        offset_y = (HEIGHT - map_h) // 2 + 20

        self.screen.fill((0, 0, 0))

        # tiles
        for y in range(world.height):
            for x in range(world.width):
                rect = pygame.Rect(offset_x + x * TILE, offset_y + y * TILE, TILE, TILE)
                if world.rows[y][x] == "#":
                    self.draw_tile(self.screen, self.assets.get("wall"), (139, 57, 57), rect)
                else:
                    self.draw_tile(self.screen, self.assets.get("floor"), (0, 0, 0), rect)

        # exit
        ex, ey = world.exit_pos
        exit_rect = pygame.Rect(offset_x + ex * TILE, offset_y + ey * TILE, TILE, TILE)
        self.draw_tile(self.screen, self.assets.get("exit"), (50, 160, 70), exit_rect)
        if not world.loot:
            pygame.draw.rect(self.screen, (120, 255, 140), exit_rect, 2)

        # loot
        for (x, y) in world.loot:
            rect = pygame.Rect(offset_x + x * TILE, offset_y + y * TILE, TILE, TILE)
            self.draw_tile(self.screen, self.assets.get("money"), (210, 170, 60), rect.inflate(-6, -6))

        # player
        px, py = self.player.pos
        prect = pygame.Rect(offset_x + px * TILE, offset_y + py * TILE, TILE, TILE)
        self.draw_tile(self.screen, self.assets.get("thief"), (220, 220, 220), prect.inflate(-2, -2))

        # police
        for p in self.police:
            x, y = p.pos
            rect = pygame.Rect(offset_x + x * TILE, offset_y + y * TILE, TILE, TILE)
            self.draw_tile(self.screen, self.assets.get("police"), (70, 120, 255), rect.inflate(-2, -2))
            if p.alert:
                pygame.draw.rect(self.screen, (255, 70, 70), rect, 2)

        self.draw_hud(offset_y)

    def draw_hud(self, map_top):
        world = self.world
        loot_left = len(world.loot)
        text = f"Level {world.level_index + 1}/{world.total_levels}   Loot: {self.player.collected}/{world.total_loot}   Left: {loot_left}"
        surf = self.font.render(text, True, (240, 240, 240))
        self.screen.blit(surf, (20, 16))

        hint = "Arrows/WASD: move   R: restart   ESC: quit"
        hint2 = "Goal: collect all money bags, then reach EXIT"
        self.screen.blit(self.small_font.render(hint, True, (250, 250, 250)), (20, 44))
        self.screen.blit(self.small_font.render(hint2, True, (250, 250, 250)), (20, 66))

        if self.state in (STATE_WIN, STATE_LOSE, STATE_ALL_DONE, STATE_MENU):
            self.draw_center_message(self.message)

    def draw_center_message(self, msg):
        panel = pygame.Surface((WIDTH - 120, 120), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 170))
        rect = panel.get_rect(center=(WIDTH // 2, HEIGHT - 80))
        self.screen.blit(panel, rect)
        color = (255, 255, 255)
        if self.state == STATE_LOSE:
            color = (255, 120, 120)
        elif self.state in (STATE_WIN, STATE_ALL_DONE):
            color = (120, 255, 140)
        text = self.big_font.render(msg, True, color)
        trect = text.get_rect(center=(WIDTH // 2, HEIGHT - 95))
        self.screen.blit(text, trect)
        sub = "ENTER: continue/start   R: restart" if self.state != STATE_ALL_DONE else "R: replay from level 1   ESC: quit"
        sub_surf = self.small_font.render(sub, True, (230, 230, 230))
        self.screen.blit(sub_surf, sub_surf.get_rect(center=(WIDTH // 2, HEIGHT - 55)))

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        if self.state == STATE_ALL_DONE:
                            self.level_index = 0
                        self.reset_level()
                    elif event.key == pygame.K_RETURN:
                        if self.state == STATE_MENU:
                            self.reset_level()
                        elif self.state == STATE_WIN:
                            self.next_level()
                        elif self.state == STATE_LOSE:
                            self.reset_level()
                        elif self.state == STATE_ALL_DONE:
                            self.level_index = 0
                            self.reset_level()
                    elif self.state == STATE_PLAY:
                        self.handle_play_input(event.key)
                elif event.type == pygame.KEYUP and self.state == STATE_PLAY:
                    self.handle_key_release(event.key)

            self.update()
            self.draw_world()
            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
