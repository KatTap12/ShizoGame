# classes/stairs.py
import pygame
from settings import *

class Stairs(pygame.sprite.Sprite):
    def __init__(self, x, y, next_level, direction="up"):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BROWN)
        
        if direction == "up":
            pygame.draw.polygon(self.image, WHITE, [(16, 8), (22, 16), (10, 16)])
            pygame.draw.rect(self.image, WHITE, (14, 16, 4, 12))
        else:
            pygame.draw.polygon(self.image, WHITE, [(16, 24), (22, 16), (10, 16)])
            pygame.draw.rect(self.image, WHITE, (14, 8, 4, 12))
            
        self.rect = self.image.get_rect(topleft=(x, y))
        self.next = next_level