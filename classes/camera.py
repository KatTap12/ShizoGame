# classes/camera.py
import pygame
from settings import *

class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        
    def apply(self, entity):
        return entity.rect.move(self.x, self.y)
        
    def update(self, target):
        self.x = SCREEN_WIDTH//2 - target.rect.centerx
        self.y = SCREEN_HEIGHT//2 - target.rect.centery