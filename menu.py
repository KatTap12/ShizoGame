# menu.py
import pygame
import sys
from settings import *

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.selected = 0
        self.options = ["НАЧАТЬ ИГРУ", "ВЫХОД"]
        self.font_big = pygame.font.Font(None, 80)
        self.font_mid = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 32)
        self.name = ""
        self.input_mode = True
        self.timer = 0
        
    def run(self):
        while True:
            self.timer += 1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    
                if self.input_mode:
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN and self.name:
                            global PLAYER_NAME
                            PLAYER_NAME = self.name
                            self.input_mode = False
                        elif event.key == pygame.K_BACKSPACE:
                            self.name = self.name[:-1]
                        elif event.unicode and (event.unicode.isalpha() or event.unicode == ' ') and len(self.name) < 15:
                            self.name += event.unicode.upper()
                else:
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_UP:
                            self.selected = (self.selected - 1) % 2
                        elif event.key == pygame.K_DOWN:
                            self.selected = (self.selected + 1) % 2
                        elif event.key == pygame.K_RETURN:
                            if self.selected == 0:
                                return "start"
                            else:
                                pygame.quit()
                                sys.exit()
                                
            self.screen.fill(BLACK)
            
            if self.input_mode:
                title = self.font_big.render("SCHIZO", True, RED)
                self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 150))
                subtitle = self.font_small.render("ПРОТОКОЛ БЕЗУМИЯ", True, GRAY)
                self.screen.blit(subtitle, (SCREEN_WIDTH//2 - subtitle.get_width()//2, 220))
                
                name_label = self.font_mid.render("ВВЕДИ ИМЯ", True, WHITE)
                self.screen.blit(name_label, (SCREEN_WIDTH//2 - name_label.get_width()//2, 300))
                
                pygame.draw.rect(self.screen, WHITE, (SCREEN_WIDTH//2 - 200, 380, 400, 60), 3)
                cursor = "█" if self.timer % 60 < 30 else ""
                text = self.font_mid.render(self.name + cursor, True, WHITE)
                self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 395))
                
                info = self.font_small.render("Нажми ENTER для продолжения", True, GRAY)
                self.screen.blit(info, (SCREEN_WIDTH//2 - info.get_width()//2, 500))
                
            else:
                title = self.font_big.render("SCHIZO", True, RED)
                self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 150))
                subtitle = self.font_small.render(f"Пациент: {PLAYER_NAME}", True, GRAY)
                self.screen.blit(subtitle, (SCREEN_WIDTH//2 - subtitle.get_width()//2, 220))
                
                for i, opt in enumerate(self.options):
                    color = RED if i == self.selected else WHITE
                    text = self.font_mid.render(opt, True, color)
                    self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 350 + i * 60))
                    
            pygame.display.flip()
            self.clock.tick(FPS)