# classes/puzzle.py
import pygame
import string
import random
from settings import *

class Puzzle(pygame.sprite.Sprite):
    def __init__(self, x, y, puzzle_type, value=None):
        super().__init__()
        self.puzzle_type = puzzle_type
        self.solved = False
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.message = ""
        
        if puzzle_type == "note":
            self.image.fill((255, 255, 200))
            self.message = value or random.choice([
                "НЕ СМОТРИ В ЗЕРКАЛО...",
                "МАМА ЖДЕТ НА ЧЕРДАКЕ",
                "КОД 1337",
                "СИНИЕ ТАБЛЕТКИ ОПАСНЫ",
                "ТЕНЬ БОИТСЯ СВЕТА",
                "СДВИГ НА 3 БУКВЫ НАЗАД",
                "ЧСЙУЖ = ПРАВДА",
                "ТЫ УЖЕ МЁРТВ",
                "ДЕНИС УМЕР 7 МИНУТ НАЗАД",
                "ПРОСТИ МЕНЯ, СЫНОК..."
            ])
        elif puzzle_type == "door":
            self.image.fill(BROWN)
            self.password = value or DOOR_CODE
            pygame.draw.rect(self.image, GRAY, (8, 12, 16, 16))
            pygame.draw.circle(self.image, YELLOW, (16, 20), 3)
        elif puzzle_type == "caesar":
            self.image.fill(GRAY)
            self.encrypted = value or "ЧСЙУЖ"
            font = pygame.font.Font(None, 18)
            text = font.render(self.encrypted, True, WHITE)
            self.image.blit(text, (4, 12))
        elif puzzle_type == "color":
            self.image.fill(WHITE)
            pygame.draw.circle(self.image, RED, (8, 16), 5)
            pygame.draw.circle(self.image, BLUE, (24, 16), 5)
            pygame.draw.circle(self.image, (128, 0, 128), (16, 16), 5)
            
    def check_solution(self, answer):
        if self.puzzle_type == "note":
            self.solved = True
            return True
        elif self.puzzle_type == "door":
            if answer == self.password:
                self.solved = True
                return True
            return False
        elif self.puzzle_type == "caesar":
            # Простой словарь для расшифровки
            cipher = {
                "Ч": "П",
                "С": "Р", 
                "Й": "А",
                "У": "В",
                "Ж": "Д"
            }
            decrypted = ""
            for char in self.encrypted:
                decrypted += cipher.get(char, char)
            print(f"Введено: {answer}")
            print(f"Расшифровано: {decrypted}")
            if answer.upper() == decrypted:
                self.solved = True
                return True
            return False
        elif self.puzzle_type == "color":
            if answer.upper() == COLOR_PUZZLE_ANSWER:
                self.solved = True
                return True
            return False
        return False
        
    def get_display_text(self):
        if self.puzzle_type == "note":
            return self.message
        elif self.puzzle_type == "door":
            return "Дверь с кодом"
        elif self.puzzle_type == "caesar":
            return f"Шифр: {self.encrypted}"
        elif self.puzzle_type == "color":
            return "Смешай цвета"
        return "Головоломка"

class PuzzleUI:
    def __init__(self, screen):
        self.screen = screen
        self.active = False
        self.puzzle = None
        self.input_text = ""
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
    def activate(self, puzzle):
        self.active = True
        self.puzzle = puzzle
        self.input_text = ""
        # Если это записка, сразу решаем и закрываем
        if puzzle.puzzle_type == "note":
            puzzle.solved = True
            self.active = False
        
    def handle_event(self, event):
        if not self.active:
            return None
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if self.puzzle.check_solution(self.input_text):
                    self.active = False
                    self.puzzle.solved = True
                    return "solved"
                else:
                    self.input_text = ""
                    return "wrong"
                    
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
                
            elif event.key == pygame.K_ESCAPE:
                self.active = False
                return "closed"
                
            else:
                if len(self.input_text) < 15:
                    self.input_text += event.unicode.upper()
                    
        return None
        
    def draw(self):
        if not self.active or not self.puzzle:
            return
            
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        window_width = 600
        window_height = 400
        window_x = (SCREEN_WIDTH - window_width) // 2
        window_y = (SCREEN_HEIGHT - window_height) // 2
        
        pygame.draw.rect(self.screen, DARK_GRAY, (window_x, window_y, window_width, window_height))
        pygame.draw.rect(self.screen, WHITE, (window_x, window_y, window_width, window_height), 3)
        
        title = self.font_medium.render("ГОЛОВОЛОМКА", True, WHITE)
        self.screen.blit(title, (window_x + 20, window_y + 20))
        
        y_offset = 80
        
        if self.puzzle.puzzle_type == "note":
            text_lines = self.puzzle.message.split('.')
            for line in text_lines:
                if line:
                    text_surf = self.font_small.render(line.strip() + '.', True, WHITE)
                    self.screen.blit(text_surf, (window_x + 50, window_y + y_offset))
                    y_offset += 30
            close_text = self.font_small.render("НАЖМИ ENTER ДЛЯ ЗАКРЫТИЯ", True, GRAY)
            self.screen.blit(close_text, (window_x + 150, window_y + 300))
            
        elif self.puzzle.puzzle_type == "caesar":
            text1 = self.font_medium.render("ЗАШИФРОВАНО:", True, WHITE)
            self.screen.blit(text1, (window_x + 50, window_y + y_offset))
            encrypted_surf = self.font_large.render(self.puzzle.encrypted, True, RED)
            self.screen.blit(encrypted_surf, (window_x + 200, window_y + y_offset + 40))
            
            y_offset += 120
            input_label = self.font_small.render("ВВЕДИ РАСШИФРОВАННОЕ СЛОВО:", True, WHITE)
            self.screen.blit(input_label, (window_x + 50, window_y + y_offset))
            self._draw_input_field(window_x, window_y + y_offset + 30)
            
        elif self.puzzle.puzzle_type == "color":
            text = self.font_medium.render("СМЕШАЙ ЦВЕТА:", True, WHITE)
            self.screen.blit(text, (window_x + 50, window_y + y_offset))
            pygame.draw.circle(self.screen, RED, (window_x + 200, window_y + y_offset + 40), 20)
            pygame.draw.circle(self.screen, BLUE, (window_x + 280, window_y + y_offset + 40), 20)
            plus_text = self.font_large.render("+", True, WHITE)
            self.screen.blit(plus_text, (window_x + 240, window_y + y_offset + 25))
            equals_text = self.font_large.render("=", True, WHITE)
            self.screen.blit(equals_text, (window_x + 320, window_y + y_offset + 25))
            pygame.draw.circle(self.screen, PURPLE, (window_x + 360, window_y + y_offset + 40), 20)
            
            y_offset += 100
            input_label = self.font_small.render("КАКОЙ ЦВЕТ ПОЛУЧИТСЯ?", True, WHITE)
            self.screen.blit(input_label, (window_x + 50, window_y + y_offset))
            self._draw_input_field(window_x, window_y + y_offset + 30)
            
        elif self.puzzle.puzzle_type == "door":
            text = self.font_medium.render("ДВЕРЬ ЗАКРЫТА НА КОД", True, WHITE)
            self.screen.blit(text, (window_x + 150, window_y + y_offset))
            y_offset += 60
            code_label = self.font_small.render("ВВЕДИ 4-ЗНАЧНЫЙ КОД:", True, WHITE)
            self.screen.blit(code_label, (window_x + 50, window_y + y_offset))
            self._draw_input_field(window_x, window_y + y_offset + 30)
            
        help_text = self.font_small.render("ENTER - ПРОВЕРИТЬ | ESC - ВЫЙТИ", True, GRAY)
        self.screen.blit(help_text, (window_x + 150, window_y + 350))
        
    def _draw_input_field(self, x, y):
        pygame.draw.rect(self.screen, BLACK, (x + 50, y, 300, 40))
        pygame.draw.rect(self.screen, WHITE, (x + 50, y, 300, 40), 2)
        input_surf = self.font_medium.render(self.input_text, True, WHITE)
        self.screen.blit(input_surf, (x + 60, y + 5))