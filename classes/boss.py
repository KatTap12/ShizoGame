import pygame
import math
import random
from settings import *

class Boss(pygame.sprite.Sprite):
    def __init__(self, x, y, player):
        super().__init__()
        self.player = player
        self.image = pygame.Surface((80, 80), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))
        self.health = BOSS_HEALTH
        self.dialogue_active = False
        self.stage = 0
        self.selected = 0
        self.attack_timer = 0
        self.tears = []
        self.dialogue_finished = False
        
        self.dialogues = [
            ("Сынок... ты пришёл... Я ждала...", ["Кто ты?", "Я не твой сын"]),
            ("Я твоя мать... Ты забыл?", ["Помню...", "Ты умерла!"]),
            ("Останься со мной... Навсегда...", ["Останусь", "Уйду", "Я понял правду"])
        ]
        
        self.draw_boss()
        
    def draw_boss(self):
        self.image.fill((0, 0, 0, 0))
        
        # Фигура матери (сидит на подоконнике)
        color = (200, 200, 200, 220)
        # Тело
        pygame.draw.ellipse(self.image, color, (20, 35, 40, 45))
        # Голова
        pygame.draw.circle(self.image, color, (40, 28), 18)
        # Платье
        pygame.draw.rect(self.image, (100, 100, 100, 200), (25, 48, 30, 35))
        # Волосы
        pygame.draw.rect(self.image, (80, 80, 80), (25, 18, 30, 12))
        # Глаза (грустные)
        pygame.draw.circle(self.image, (100, 100, 100), (32, 25), 4)
        pygame.draw.circle(self.image, (100, 100, 100), (48, 25), 4)
        pygame.draw.circle(self.image, BLACK, (32, 25), 2)
        pygame.draw.circle(self.image, BLACK, (48, 25), 2)
        # Брови (грустные)
        pygame.draw.arc(self.image, BLACK, (28, 20, 8, 6), 3.14, 2*3.14, 2)
        pygame.draw.arc(self.image, BLACK, (44, 20, 8, 6), 3.14, 2*3.14, 2)
        # Рот
        pygame.draw.arc(self.image, BLACK, (35, 32, 10, 8), 0, 3.14, 2)
        # Слёзы
        pygame.draw.line(self.image, LIGHT_BLUE, (34, 30), (34, 40), 1)
        pygame.draw.line(self.image, LIGHT_BLUE, (46, 30), (46, 40), 1)
        
    def start_dialogue(self):
        self.dialogue_active = True
        self.stage = 0
        self.next_dialogue()
        
    def next_dialogue(self):
        if self.stage < len(self.dialogues):
            self.text, self.options = self.dialogues[self.stage]
            self.stage += 1
            return True
        else:
            self.dialogue_active = False
            self.dialogue_finished = True
            return False
            
    def select_option(self, d):
        self.selected = (self.selected + d) % len(self.options)
        
    def choose_option(self):
        return self.next_dialogue()
        
    def update(self):
        # Босс не стреляет во время диалога
        if self.dialogue_active or self.dialogue_finished:
            return
            
        self.attack_timer += 1
        
        # Медленные слёзы только если игрок близко
        if self.attack_timer > 90:
            dist_to_player = math.hypot(self.rect.centerx - self.player.rect.centerx,
                                        self.rect.centery - self.player.rect.centery)
            if dist_to_player < 300:
                self.attack_timer = 0
                tear = {
                    "rect": pygame.Rect(self.rect.centerx - 3, self.rect.centery + 20, 6, 6),
                    "dx": random.randint(-2, 2),
                    "dy": random.randint(2, 4)
                }
                self.tears.append(tear)
            
        # Обновляем слёзы
        for tear in self.tears[:]:
            tear["rect"].x += tear["dx"]
            tear["rect"].y += tear["dy"]
            if tear["rect"].y > SCREEN_HEIGHT:
                self.tears.remove(tear)
            elif tear["rect"].colliderect(self.player.rect):
                self.player.take_damage(BOSS_TEAR_DAMAGE)
                self.tears.remove(tear)
                
    def draw_dialogue(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        font = pygame.font.Font(None, 42)
        font_small = pygame.font.Font(None, 36)
        
        if self.stage > 0:
            text = font.render(self.dialogues[self.stage-1][0], True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH//2, 250))
            screen.blit(text, text_rect)
            
            for i, opt in enumerate(self.options):
                color = RED if i == self.selected else WHITE
                opt_text = font_small.render(opt, True, color)
                opt_rect = opt_text.get_rect(center=(SCREEN_WIDTH//2, 380 + i * 50))
                screen.blit(opt_text, opt_rect)
                
    def draw_tears(self, screen, camera):
        for tear in self.tears:
            pygame.draw.circle(screen, LIGHT_BLUE, 
                             (tear["rect"].x + camera.x, tear["rect"].y + camera.y), 3)