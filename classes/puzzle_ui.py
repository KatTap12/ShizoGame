# classes/puzzle_ui.py
import pygame
import string
from settings import *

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
        """Активирует UI для головоломки"""
        self.active = True
        self.puzzle = puzzle
        self.input_text = ""
        
    def handle_event(self, event):
        """Обработка событий для UI"""
        if not self.active:
            return None
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                # Проверяем решение
                if self.puzzle.check_solution(self.input_text):
                    self.active = False
                    return "solved"
                else:
                    self.input_text = ""  # очищаем при ошибке
                    
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
                
            elif event.key == pygame.K_ESCAPE:
                self.active = False
                
            else:
                # Добавляем символ
                if len(self.input_text) < 10:
                    if event.unicode.isalnum() or event.unicode.upper() in "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ":
                        self.input_text += event.unicode.upper()
                        
        return None
        
    def draw(self):
        """Рисует интерфейс головоломки"""
        if not self.active or not self.puzzle:
            return
            
        # Затемняем фон
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Рисуем окно головоломки
        window_width = 600
        window_height = 400
        window_x = (SCREEN_WIDTH - window_width) // 2
        window_y = (SCREEN_HEIGHT - window_height) // 2
        
        pygame.draw.rect(self.screen, DARK_GRAY, (window_x, window_y, window_width, window_height))
        pygame.draw.rect(self.screen, WHITE, (window_x, window_y, window_width, window_height), 3)
        
        # Заголовок
        title = f"ГОЛОВОЛОМКА: {self.puzzle.puzzle_type.upper()}"
        title_surf = self.font_medium.render(title, True, WHITE)
        self.screen.blit(title_surf, (window_x + 20, window_y + 20))
        
        # Содержимое в зависимости от типа
        y_offset = 80
        
        if self.puzzle.puzzle_type == "note":
            # Просто показываем записку
            note_lines = self.puzzle.message.split('.')
            for line in note_lines:
                if line:
                    text_surf = self.font_small.render(line.strip() + '.', True, WHITE)
                    self.screen.blit(text_surf, (window_x + 50, window_y + y_offset))
                    y_offset += 30
                    
            # Кнопка закрыть
            close_text = self.font_small.render("НАЖМИ ENTER ДЛЯ ЗАКРЫТИЯ", True, GRAY)
            self.screen.blit(close_text, (window_x + 150, window_y + 300))
            
        elif self.puzzle.puzzle_type == "caesar":
            # Показываем зашифрованное слово
            text1 = self.font_medium.render("ЗАШИФРОВАНО:", True, WHITE)
            self.screen.blit(text1, (window_x + 50, window_y + y_offset))
            
            encrypted_surf = self.font_large.render(self.puzzle.encrypted, True, RED)
            self.screen.blit(encrypted_surf, (window_x + 200, window_y + y_offset + 40))
            
            # Поле ввода
            y_offset += 120
            input_label = self.font_small.render("ВВЕДИ РАСШИФРОВАННОЕ СЛОВО:", True, WHITE)
            self.screen.blit(input_label, (window_x + 50, window_y + y_offset))
            
            pygame.draw.rect(self.screen, BLACK, (window_x + 50, window_y + y_offset + 30, 300, 40))
            pygame.draw.rect(self.screen, WHITE, (window_x + 50, window_y + y_offset + 30, 300, 40), 2)
            
            input_surf = self.font_medium.render(self.input_text, True, WHITE)
            self.screen.blit(input_surf, (window_x + 60, window_y + y_offset + 35))
            
        elif self.puzzle.puzzle_type == "color":
            # Показываем цветовую головоломку
            color1 = self.puzzle.color_puzzle["color1"]
            color2 = self.puzzle.color_puzzle["color2"]
            
            text = self.font_medium.render("СМЕШАЙ ЦВЕТА:", True, WHITE)
            self.screen.blit(text, (window_x + 50, window_y + y_offset))
            
            # Рисуем цветные круги
            pygame.draw.circle(self.screen, color1, (window_x + 200, window_y + y_offset + 40), 20)
            pygame.draw.circle(self.screen, color2, (window_x + 280, window_y + y_offset + 40), 20)
            
            plus_text = self.font_large.render("+", True, WHITE)
            self.screen.blit(plus_text, (window_x + 240, window_y + y_offset + 25))
            
            equals_text = self.font_large.render("=", True, WHITE)
            self.screen.blit(equals_text, (window_x + 320, window_y + y_offset + 25))
            
            # Поле ввода для ответа
            y_offset += 100
            input_label = self.font_small.render("КАКОЙ ЦВЕТ ПОЛУЧИТСЯ?", True, WHITE)
            self.screen.blit(input_label, (window_x + 50, window_y + y_offset))
            
            pygame.draw.rect(self.screen, BLACK, (window_x + 50, window_y + y_offset + 30, 300, 40))
            pygame.draw.rect(self.screen, WHITE, (window_x + 50, window_y + y_offset + 30, 300, 40), 2)
            
            input_surf = self.font_medium.render(self.input_text, True, WHITE)
            self.screen.blit(input_surf, (window_x + 60, window_y + y_offset + 35))
            
        elif self.puzzle.puzzle_type == "door":
            # Дверь с кодом
            text = self.font_medium.render("ДВЕРЬ ЗАКРЫТА НА КОД", True, WHITE)
            self.screen.blit(text, (window_x + 150, window_y + y_offset))
            
            y_offset += 60
            code_label = self.font_small.render("ВВЕДИ 4-ЗНАЧНЫЙ КОД:", True, WHITE)
            self.screen.blit(code_label, (window_x + 50, window_y + y_offset))
            
            pygame.draw.rect(self.screen, BLACK, (window_x + 50, window_y + y_offset + 30, 300, 40))
            pygame.draw.rect(self.screen, WHITE, (window_x + 50, window_y + y_offset + 30, 300, 40), 2)
            
            input_surf = self.font_medium.render(self.input_text, True, WHITE)
            self.screen.blit(input_surf, (window_x + 60, window_y + y_offset + 35))
            
        # Инструкция
        help_text = self.font_small.render("ENTER - ПРОВЕРИТЬ | ESC - ВЫЙТИ", True, GRAY)
        self.screen.blit(help_text, (window_x + 150, window_y + 350))