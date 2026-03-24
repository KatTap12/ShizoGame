# settings.py
import pygame
import os

# Размеры экрана
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60
TILE_SIZE = 32

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
DARK_RED = (150, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 150, 0)
BLUE = (0, 0, 255)
LIGHT_BLUE = (173, 216, 230)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
BROWN = (139, 69, 19)
PURPLE = (128, 0, 128)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)

# Настройки игрока
PLAYER_SPEED = 5
PLAYER_SIZE = 32
START_SANITY = 100
MAX_SANITY = 100
MIN_SANITY = 0
SANITY_DRAIN = 0.08
INVULN_FRAMES = 45
SPEED_BOOST_DURATION = 180

# Таблетки
PILL_TYPES = {
    "white": {"color": WHITE, "boost": 30, "name": "Белая таблетка", "effect": "Рассудок +30", "speed_boost": False},
    "red": {"color": RED, "boost": 50, "name": "Красная таблетка", "effect": "Рассудок +50 + Ускорение", "speed_boost": True},
    "blue": {"color": BLUE, "boost": -20, "name": "Синяя таблетка", "effect": "Рассудок -20 (Опасно!)", "speed_boost": False}
}

# Монстры
SHADOW_SPEED = 1.5
SHADOW_DAMAGE = 15
SHADOW_RANGE = 350
SHADOW_RESPAWN = 180

NURSE_SPEED = 1.8
NURSE_DAMAGE = 10
NURSE_RANGE = 300

FACE_DAMAGE = 5
FACE_RANGE = 200

LIFTER_SPEED = 1.2
LIFTER_DAMAGE = 20

CHILD_DAMAGE = 30

# Босс
BOSS_HEALTH = 100
BOSS_DAMAGE = 20
BOSS_SPEED = 1.5
BOSS_TEAR_DAMAGE = 5

# Шифры
CAESAR_SHIFT = 3
DOOR_CODE = "1337"
COLOR_PUZZLE_ANSWER = "ФИОЛЕТОВЫЙ"

# Концовки
ENDINGS = {
    "jump": {"title": "ПРЫЖОК В БЕСКОНЕЧНОСТЬ", "color": DARK_RED,
             "text": ["Ты прыгнул в окно...", "Ты падаешь уже 10 лет...", "Ты будешь падать вечно...", "", "Нажми любую клавишу"]},
    "stay": {"title": "ЗАБВЕНИЕ", "color": BLUE,
             "text": ["Ты остался с матерью...", "Теперь ты часть её...", "Навсегда...", "", "Нажми любую клавишу"]},
    "truth": {"title": "ПРОЗРЕНИЕ", "color": PURPLE,
              "text": ["Ты понял правду...", "Ты не Денис...", "Ты - его шизофрения...", "Ты ищешь нового носителя...", "Нажми любую клавишу"]}
}

PLAYER_NAME = ""
BASE_PATH = os.path.dirname(__file__)