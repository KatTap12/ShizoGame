# classes/lifter.py
import pygame
import math
import random
from settings import *

class Lifter(pygame.sprite.Sprite):
    def __init__(self, x, y, player):
        super().__init__()
        self.player = player
        self.x = x
        self.y = y
        self.image = pygame.Surface((48, 48), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = LIFTER_SPEED
        self.pulse = 0
        self.draw_lifter()
        
    def draw_lifter(self):
        self.image.fill((0, 0, 0, 0))
        
        # Тело из рук
        color = (100, 50, 50, 200)
        
        for i in range(5):
            offset = int(10 * math.sin(self.pulse / 10 + i))
            pygame.draw.ellipse(self.image, color, (16 + i*2, 8 + offset, 8, 16))
            
        # Трубки
        pygame.draw.line(self.image, GRAY, (24, 24), (32, 32), 2)
        pygame.draw.line(self.image, GRAY, (24, 24), (16, 32), 2)
        
        # Глаза
        pygame.draw.circle(self.image, RED, (24, 18), 4)
        pygame.draw.circle(self.image, RED, (24, 18), 2)
        
    def update(self, walls):
        self.pulse += 1
        self.draw_lifter()
        
        dx = self.player.rect.centerx - self.rect.centerx
        dy = self.player.rect.centery - self.rect.centery
        dist = math.hypot(dx, dy)
        
        if dist < 40:
            self.player.take_damage(LIFTER_DAMAGE)
        elif dist < 250:
            if dist > 0:
                self.x += (dx / dist) * self.speed
                self.y += (dy / dist) * self.speed
                self.rect.topleft = (self.x, self.y)