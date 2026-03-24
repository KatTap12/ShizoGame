# classes/player.py
import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.width = PLAYER_SIZE
        self.height = PLAYER_SIZE
        
        self.image = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(x, y))
        
        self.sanity = START_SANITY
        self.base_speed = PLAYER_SPEED
        self.speed = PLAYER_SPEED
        self.pills = 0
        self.deaths = 0
        self.speed_boost_timer = 0
        
        self.direction = "down"
        self.anim_timer = 0
        self.moving = False
        
        self.invulnerable = 0
        self.flash = 0
        
        self.draw_player()
        
    def draw_player(self):
        self.image.fill((0, 0, 0, 0))
        
        if self.sanity > 70:
            color = GREEN
        elif self.sanity > 30:
            color = YELLOW
        else:
            color = RED
            
        if self.invulnerable > 0 and (self.flash // 5) % 2 == 0:
            color = WHITE
            
        # Тело
        pygame.draw.ellipse(self.image, color, (4, 8, 24, 24))
        pygame.draw.circle(self.image, color, (16, 12), 10)
        
        # Глаза
        eye_color = BLACK
        if self.direction == "right":
            pygame.draw.circle(self.image, eye_color, (22, 10), 3)
            pygame.draw.circle(self.image, eye_color, (22, 18), 3)
        elif self.direction == "left":
            pygame.draw.circle(self.image, eye_color, (10, 10), 3)
            pygame.draw.circle(self.image, eye_color, (10, 18), 3)
        else:
            pygame.draw.circle(self.image, eye_color, (12, 10), 3)
            pygame.draw.circle(self.image, eye_color, (20, 10), 3)
            
        # Ноги
        if self.moving:
            offset = 2 if self.anim_timer > 10 else 0
            pygame.draw.line(self.image, color, (12, 28), (8, 32 + offset), 3)
            pygame.draw.line(self.image, color, (20, 28), (24, 32 + offset), 3)
        else:
            pygame.draw.line(self.image, color, (12, 28), (12, 32), 3)
            pygame.draw.line(self.image, color, (20, 28), (20, 32), 3)
            
    def move(self, dx, dy, walls):
        if dx == 0 and dy == 0:
            self.moving = False
            return
            
        self.moving = True
        
        if dx > 0:
            self.direction = "right"
        elif dx < 0:
            self.direction = "left"
        elif dy > 0:
            self.direction = "down"
        elif dy < 0:
            self.direction = "up"
            
        old_rect = self.rect.copy()
        
        self.rect.x += dx
        self.rect.y += dy
        
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                self.rect = old_rect
                break
        
        self.x = self.rect.x
        self.y = self.rect.y
        
    def update(self, dx, dy):
        if dx != 0 or dy != 0:
            self.anim_timer += 1
            if self.anim_timer > 20:
                self.anim_timer = 0
        else:
            self.anim_timer = 0
            
        if self.invulnerable > 0:
            self.invulnerable -= 1
            self.flash += 1
            
        if self.speed_boost_timer > 0:
            self.speed_boost_timer -= 1
            self.speed = self.base_speed + 3
        else:
            self.speed = self.base_speed
            
        self.draw_player()
        
    def collect_pill(self, pill_type):
        data = PILL_TYPES[pill_type]
        self.sanity = min(MAX_SANITY, self.sanity + data["boost"])
        self.pills += 1
        
        if data.get("speed_boost"):
            self.speed_boost_timer = SPEED_BOOST_DURATION
            
        return data["boost"]
        
    def take_damage(self, amount):
        if self.invulnerable <= 0:
            self.sanity = max(0, self.sanity - amount)
            self.invulnerable = INVULN_FRAMES
            return True
        return False
        
    def draw_ui(self, screen):
        font = pygame.font.Font(None, 28)
        
        bar_w = 250
        bar_h = 20
        pygame.draw.rect(screen, DARK_GRAY, (20, 20, bar_w, bar_h))
        fill = (self.sanity / 100) * bar_w
        color = GREEN if self.sanity > 70 else YELLOW if self.sanity > 30 else RED
        pygame.draw.rect(screen, color, (20, 20, fill, bar_h))
        pygame.draw.rect(screen, WHITE, (20, 20, bar_w, bar_h), 2)
        
        screen.blit(font.render(f"Рассудок: {int(self.sanity)}%", True, WHITE), (20, 45))
        screen.blit(font.render(f"Таблетки: {self.pills}", True, WHITE), (20, 70))
        screen.blit(font.render(f"Смертей: {self.deaths}", True, RED), (20, 95))
        
        if self.speed_boost_timer > 0:
            boost_text = font.render(f"УСКОРЕНИЕ!", True, YELLOW)
            screen.blit(boost_text, (20, 120))
        
        if PLAYER_NAME:
            screen.blit(font.render(f"Пациент: {PLAYER_NAME}", True, GRAY), (SCREEN_WIDTH - 200, 20))