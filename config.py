import pygame

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60
TILE_SIZE = 40

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
MEDIUM_GRAY = (96, 96, 96)
LIGHT_GRAY = (192, 192, 192)
BROWN = (139, 69, 19)
DARK_BROWN = (101, 67, 33)
LIGHT_BROWN = (210, 180, 140)
GOLD = (255, 215, 0)
PURPLE = (128, 0, 128)
LIGHT_PURPLE = (200, 130, 255)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)
DARK_BLUE = (30, 60, 114)
SILVER = (192, 192, 192)
GLASS_COLOR = (173, 216, 230)
TRANSPARENT_GLASS = (200, 230, 255)

PLAYER1_COLOR = BLUE
PLAYER2_COLOR = RED
GUARD_COLOR = DARK_BROWN
DISPLAY_CASE_COLOR = GRAY
LASER_COLOR = RED
ROPE_COLOR = ORANGE
WALL_COLOR = DARK_GRAY
FLOOR_COLOR = LIGHT_GRAY
EXIT_COLOR = GREEN
GEM_COLOR = PURPLE

PLAYER1_START_POS = (100, 100)
PLAYER2_START_POS = (120, 100)

MAX_ROPE_LENGTH = 150
ROPE_ELASTICITY = 0.5
PLAYER_SPEED = 200
PLAYER_FRICTION = 0.9

GAME_TIME = 180

GUARD_PATROLS = {
    (200, 200): [(200, 200), (400, 200), (400, 400), (200, 400)],
    (800, 300): [(800, 300), (800, 500), (1000, 500), (1000, 300)],
    (500, 600): [(500, 600), (700, 600)]
}

DISPLAY_CASE_POSITIONS = [
    (300, 300),
    (600, 200),
    (900, 400),
    (400, 500),
    (700, 600)
]

LASER_CONFIGS = [
    {'start': (500, 100), 'end': (500, 300), 'on_cycle': 3000, 'off_cycle': 2000},
    {'start': (100, 400), 'end': (300, 400), 'on_cycle': 2000, 'off_cycle': 1000},
    {'start': (800, 200), 'end': (1000, 300), 'on_cycle': 4000, 'off_cycle': 2000},
    {'start': (600, 500), 'end': (600, 700), 'on_cycle': 2500, 'off_cycle': 1500}
]

ASSETS_DIR = "assets"
PLAYER1_SPRITE = f"{ASSETS_DIR}/player1.png"
PLAYER2_SPRITE = f"{ASSETS_DIR}/player2.png"
GUARD_SPRITE = f"{ASSETS_DIR}/guard.png"
DISPLAY_CASE_SPRITE = f"{ASSETS_DIR}/display_case.png"
GEM_SPRITE = f"{ASSETS_DIR}/gem.png"
LASER_SPRITE = f"{ASSETS_DIR}/laser.png"
MAP_SPRITE = f"{ASSETS_DIR}/map.png"

PYGAME_KEYS = {
    'up': pygame.K_w,
    'down': pygame.K_s,
    'left': pygame.K_a,
    'right': pygame.K_d,
    'interact': pygame.K_e
}

PYGAME_KEYS_PLAYER2 = {
    'up': pygame.K_UP,
    'down': pygame.K_DOWN,
    'left': pygame.K_LEFT,
    'right': pygame.K_RIGHT,
    'interact': pygame.K_RETURN
}
