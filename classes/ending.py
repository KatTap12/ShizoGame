# classes/ending.py
import pygame
import sys
from settings import *

class Ending:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        
    def show(self, etype):
        font = pygame.font.Font(None, 72)
        font_small = pygame.font.Font(None, 48)
        
        if etype not in ENDINGS:
            return
            
        data = ENDINGS[etype]
        timer = 0
        running = True
        
        while running:
            timer += 1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    running = False
                    
            self.screen.fill(BLACK)
            
            title = font.render(data["title"], True, data["color"])
            self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 200))
            
            y = 350
            for line in data["text"]:
                text = font_small.render(line, True, WHITE)
                self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, y))
                y += 60
                
            pygame.display.flip()
            self.clock.tick(FPS)    