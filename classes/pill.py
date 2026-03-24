# classes/pill.py
import pygame
import math
from settings import *

class Pill(pygame.sprite.Sprite):
    def __init__(self, x, y, pill_type="white"):
        super().__init__()
        self.pill_type = pill_type
        self.data = PILL_TYPES[pill_type]
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))
        self.pulse = 0
        self.draw_pill()
        
    def draw_pill(self):
        self.image.fill((0, 0, 0, 0))
        glow = 150 + int(50 * math.sin(self.pulse / 10))
        color = (*self.data["color"], min(255, glow))
        pygame.draw.ellipse(self.image, color, (0, 5, 20, 10))
        pygame.draw.rect(self.image, color, (2, 5, 16, 10))
        pygame.draw.ellipse(self.image, color, (0, 5, 20, 10))
        
    def update(self):
        self.pulse += 1
        self.draw_pill()