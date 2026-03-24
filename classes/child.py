# classes/child.py
import pygame
import math
from settings import *

class Child(pygame.sprite.Sprite):
    def __init__(self, x, y, player):
        super().__init__()
        self.player = player
        self.x = x
        self.y = y
        self.image = pygame.Surface((32, 32), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.active = True
        self.timer = 0
        self.draw_child()
        
    def draw_child(self):
        self.image.fill((0, 0, 0, 0))
        
        # Пижама
        color = (100, 100, 150, 200)
        pygame.draw.ellipse(self.image, color, (4, 12, 24, 20))
        pygame.draw.circle(self.image, color, (16, 12), 10)
        
        # Лицо
        pygame.draw.circle(self.image, WHITE, (12, 10), 3)
        pygame.draw.circle(self.image, WHITE, (20, 10), 3)
        pygame.draw.arc(self.image, RED, (12, 14, 8, 6), 0, math.pi, 2)
        
        # Игрушка
        pygame.draw.circle(self.image, BROWN, (26, 24), 4)
        
    def update(self, walls):
        self.timer += 1
        
        if self.active:
            dx = self.player.rect.centerx - self.rect.centerx
            dy = self.player.rect.centery - self.rect.centery
            dist = math.hypot(dx, dy)
            
            if dist < 50:
                self.player.take_damage(CHILD_DAMAGE)
                self.active = False