# classes/nurse.py
import pygame
import math
import random
from settings import *

class Nurse(pygame.sprite.Sprite):
    def __init__(self, x, y, player):
        super().__init__()
        self.player = player
        self.x = x
        self.y = y
        self.image = pygame.Surface((32, 32), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = NURSE_SPEED
        self.pulse = 0
        self.draw_nurse()
        
    def draw_nurse(self):
        self.image.fill((0, 0, 0, 0))
        
        # Белый халат
        pygame.draw.rect(self.image, WHITE, (8, 8, 16, 24))
        pygame.draw.circle(self.image, WHITE, (16, 12), 10)
        
        # Шприц
        pygame.draw.rect(self.image, GRAY, (24, 16, 8, 4))
        pygame.draw.circle(self.image, RED, (32, 18), 3)
        
        # Красный крест
        pygame.draw.line(self.image, RED, (14, 20), (18, 24), 2)
        pygame.draw.line(self.image, RED, (18, 20), (14, 24), 2)
        
        # Глаза
        pygame.draw.circle(self.image, BLACK, (12, 10), 2)
        pygame.draw.circle(self.image, BLACK, (20, 10), 2)
        
    def update(self, walls):
        self.pulse += 1
        
        dx = self.player.rect.centerx - self.rect.centerx
        dy = self.player.rect.centery - self.rect.centery
        dist = math.hypot(dx, dy)
        
        if dist < 35:
            self.player.take_damage(NURSE_DAMAGE)
        elif dist < NURSE_RANGE:
            if dist > 0:
                self.x += (dx / dist) * self.speed
                self.y += (dy / dist) * self.speed
                self.rect.topleft = (self.x, self.y)