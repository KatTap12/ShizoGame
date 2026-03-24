# classes/shadow.py
import pygame
import math
import random
from settings import *

class Shadow(pygame.sprite.Sprite):
    def __init__(self, x, y, player):
        super().__init__()
        self.player = player
        self.x = x
        self.y = y
        self.width = 32
        self.height = 32
        self.image = pygame.Surface((32, 32), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = SHADOW_SPEED
        self.visible = True
        self.timer = 0
        self.pulse = 0
        self.draw_shadow()
        
    def draw_shadow(self):
        self.image.fill((0, 0, 0, 0))
        alpha = 150 + int(30 * math.sin(self.pulse / 10))
        color = (0, 0, 0, alpha)
        
        pygame.draw.ellipse(self.image, color, (4, 8, 24, 24))
        pygame.draw.circle(self.image, color, (16, 12), 10)
        pygame.draw.rect(self.image, color, (12, 20, 8, 10))
        
        if self.visible:
            pygame.draw.circle(self.image, (255, 0, 0, 200), (12, 10), 3)
            pygame.draw.circle(self.image, (255, 0, 0, 200), (20, 10), 3)
            
    def update(self, walls):
        self.pulse += 1
        self.draw_shadow()
        
        if not self.visible:
            self.timer += 1
            if self.timer > SHADOW_RESPAWN:
                self.visible = True
                self.timer = 0
                self.x = random.randint(100, SCREEN_WIDTH - 100)
                self.y = random.randint(100, SCREEN_HEIGHT - 100)
                self.rect.topleft = (self.x, self.y)
            return
            
        dx = self.player.rect.centerx - self.rect.centerx
        dy = self.player.rect.centery - self.rect.centery
        dist = math.hypot(dx, dy)
        
        if dist < 35:
            self.player.take_damage(SHADOW_DAMAGE)
            self.visible = False
        elif dist < SHADOW_RANGE:
            if dist > 0:
                self.x += (dx / dist) * self.speed
                self.y += (dy / dist) * self.speed
                self.rect.topleft = (self.x, self.y)