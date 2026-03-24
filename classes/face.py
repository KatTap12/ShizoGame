# classes/face.py
import pygame
import math
import random
from settings import *

class Face(pygame.sprite.Sprite):
    def __init__(self, x, y, player):
        super().__init__()
        self.player = player
        self.x = x
        self.y = y
        self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.visible = True
        self.timer = 0
        self.whisper_timer = 0
        self.draw_face()
        
    def draw_face(self):
        self.image.fill((0, 0, 0, 0))
        
        # Лицо
        alpha = 100 + int(50 * math.sin(self.timer / 20))
        color = (150, 150, 150, alpha)
        
        pygame.draw.ellipse(self.image, color, (4, 4, 32, 32))
        
        # Глаза
        pygame.draw.circle(self.image, RED, (12, 18), 3)
        pygame.draw.circle(self.image, RED, (28, 18), 3)
        
        # Рот
        pygame.draw.arc(self.image, RED, (12, 24, 16, 12), 0, math.pi, 2)
        
    def update(self, walls):
        self.timer += 1
        self.draw_face()
        
        dx = self.player.rect.centerx - self.rect.centerx
        dy = self.player.rect.centery - self.rect.centery
        dist = math.hypot(dx, dy)
        
        if dist < FACE_RANGE and self.visible:
            self.whisper_timer += 1
            if self.whisper_timer > 30:
                self.player.take_damage(FACE_DAMAGE)
                self.whisper_timer = 0