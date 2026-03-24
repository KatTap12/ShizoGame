# main.py
import pygame
import sys
import random
import math
from settings import *
from menu import Menu
from classes.player import Player
from classes.camera import Camera
from classes.pill import Pill
from classes.shadow import Shadow
from classes.nurse import Nurse
from classes.face import Face
from classes.lifter import Lifter
from classes.child import Child
from classes.boss import Boss
from classes.stairs import Stairs
from classes.puzzle import Puzzle, PuzzleUI
from classes.ending import Ending

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(GRAY)
        self.rect = self.image.get_rect(topleft=(x, y))

class Game:
    def __init__(self):
        pygame.init()
        # pygame.mixer.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("SCHIZO: ПРОТОКОЛ БЕЗУМИЯ")
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.level = 0
        self.state = "menu"
        
        self.all_sprites = pygame.sprite.Group()
        self.walls = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        self.shadows = pygame.sprite.Group()
        self.nurses = pygame.sprite.Group()
        self.faces = pygame.sprite.Group()
        self.lifters = pygame.sprite.Group()
        self.children = pygame.sprite.Group()
        self.puzzles = pygame.sprite.Group()
        self.stairs = pygame.sprite.Group()
        
        self.player = None
        self.camera = Camera()
        self.menu = Menu(self.screen)
        self.boss = None
        self.ending = Ending(self.screen)
        self.puzzle_ui = PuzzleUI(self.screen)
        
        self.boss_dialogue = False
        self.final_choice = False
        self.choice_selected = 0
        self.choice_options = ["ПРЫГНУТЬ", "ОСТАТЬСЯ", "ПОНЯТЬ ПРАВДУ"]
        
        self.message = ""
        self.message_timer = 0
        self.wrong_answer_timer = 0
        
        self.door_solved = False
        self.caesar_solved = False
        self.color_solved = False
        
    def load_level(self, num):
        print(f"Загрузка этажа {num}")
        self.all_sprites.empty()
        self.walls.empty()
        self.items.empty()
        self.shadows.empty()
        self.nurses.empty()
        self.faces.empty()
        self.lifters.empty()
        self.children.empty()
        self.puzzles.empty()
        self.stairs.empty()
        self.boss = None
        
        # Стены по краям
        for x in range(0, SCREEN_WIDTH, TILE_SIZE):
            w = Wall(x, 0)
            self.walls.add(w)
            self.all_sprites.add(w)
            w = Wall(x, SCREEN_HEIGHT - TILE_SIZE)
            self.walls.add(w)
            self.all_sprites.add(w)
        for y in range(0, SCREEN_HEIGHT, TILE_SIZE):
            w = Wall(0, y)
            self.walls.add(w)
            self.all_sprites.add(w)
            w = Wall(SCREEN_WIDTH - TILE_SIZE, y)
            self.walls.add(w)
            self.all_sprites.add(w)
            
        # Игрок
        self.player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)
        self.all_sprites.add(self.player)
        
        # Заполнение уровня
        if num == 0:
            self.create_basement()
        elif num == 1:
            self.create_floor1()
        elif num == 2:
            self.create_floor2()
        elif num == 3:
            self.create_floor3()
        elif num == 4:
            self.create_floor4()
        elif num == 5:
            self.create_attic()
            
        self.level = num
        self.show_message(f"Этаж {num} | Найди лестницу и нажми E")
        
    def create_basement(self):
        # Белые таблетки (5 штук)
        for _ in range(5):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "white")
            self.items.add(p)
            self.all_sprites.add(p)
        
        # Тени (2 штуки)
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            s = Shadow(x, y, self.player)
            self.shadows.add(s)
            self.all_sprites.add(s)
        
        # Записка
        note = Puzzle(SCREEN_WIDTH//2, SCREEN_HEIGHT//2, "note", "НЕ СМОТРИ В ЗЕРКАЛО...")
        self.puzzles.add(note)
        self.all_sprites.add(note)
        
        # Лестница наверх
        stairs = Stairs(SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100, 1, "up")
        self.stairs.add(stairs)
        self.all_sprites.add(stairs)
        
    def create_floor1(self):
        # Таблетки: 4 белых, 2 красных
        for _ in range(4):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "white")
            self.items.add(p)
            self.all_sprites.add(p)
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "red")
            self.items.add(p)
            self.all_sprites.add(p)
        
        # Тени (3 штуки)
        for _ in range(3):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            s = Shadow(x, y, self.player)
            self.shadows.add(s)
            self.all_sprites.add(s)
        
        # Медсёстры (2 штуки)
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            n = Nurse(x, y, self.player)
            self.nurses.add(n)
            self.all_sprites.add(n)
        
        # Записки
        note1 = Puzzle(200, 200, "note", "КОД 1337")
        note2 = Puzzle(800, 600, "note", "СИНИЕ ТАБЛЕТКИ ОПАСНЫ")
        self.puzzles.add(note1, note2)
        self.all_sprites.add(note1, note2)
        
        # Дверь с кодом
        door = Puzzle(SCREEN_WIDTH//2, SCREEN_HEIGHT//2, "door", DOOR_CODE)
        self.puzzles.add(door)
        self.all_sprites.add(door)
        
        # Лестницы
        stairs_down = Stairs(100, SCREEN_HEIGHT - 100, 0, "down")
        stairs_up = Stairs(SCREEN_WIDTH - 100, 100, 2, "up")
        self.stairs.add(stairs_down, stairs_up)
        self.all_sprites.add(stairs_down, stairs_up)
        
    def create_floor2(self):
        # Таблетки: 3 белых, 2 красных, 1 синяя
        for _ in range(3):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "white")
            self.items.add(p)
            self.all_sprites.add(p)
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "red")
            self.items.add(p)
            self.all_sprites.add(p)
        x = random.randint(100, SCREEN_WIDTH - 100)
        y = random.randint(100, SCREEN_HEIGHT - 100)
        p = Pill(x, y, "blue")
        self.items.add(p)
        self.all_sprites.add(p)
        
        # Тени (4 штуки)
        for _ in range(4):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            s = Shadow(x, y, self.player)
            self.shadows.add(s)
            self.all_sprites.add(s)
        
        # Медсёстры (2 штуки)
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            n = Nurse(x, y, self.player)
            self.nurses.add(n)
            self.all_sprites.add(n)
        
        # Лица в стенах (3 штуки)
        for _ in range(3):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            f = Face(x, y, self.player)
            self.faces.add(f)
            self.all_sprites.add(f)
        
        # Записки
        note1 = Puzzle(300, 300, "note", "МАМА ЖДЕТ НА ЧЕРДАКЕ")
        note2 = Puzzle(700, 500, "note", "ТЕНЬ БОИТСЯ СВЕТА")
        self.puzzles.add(note1, note2)
        self.all_sprites.add(note1, note2)
        
        # Лестницы
        stairs_down = Stairs(100, SCREEN_HEIGHT - 100, 1, "down")
        stairs_up = Stairs(SCREEN_WIDTH - 100, 100, 3, "up")
        self.stairs.add(stairs_down, stairs_up)
        self.all_sprites.add(stairs_down, stairs_up)
        
    def create_floor3(self):
        # Таблетки: 2 белых, 3 синих
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "white")
            self.items.add(p)
            self.all_sprites.add(p)
        for _ in range(3):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "blue")
            self.items.add(p)
            self.all_sprites.add(p)
        
        # Тени (5 штук)
        for _ in range(5):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            s = Shadow(x, y, self.player)
            self.shadows.add(s)
            self.all_sprites.add(s)
        
        # Медсёстры (2 штуки)
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            n = Nurse(x, y, self.player)
            self.nurses.add(n)
            self.all_sprites.add(n)
        
        # Лица в стенах (3 штуки)
        for _ in range(3):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            f = Face(x, y, self.player)
            self.faces.add(f)
            self.all_sprites.add(f)
        
        # Лифтер
        lifter = Lifter(SCREEN_WIDTH//2, SCREEN_HEIGHT//2, self.player)
        self.lifters.add(lifter)
        self.all_sprites.add(lifter)
        
        # Записки
        note1 = Puzzle(200, 200, "note", "СДВИГ НА 3 БУКВЫ НАЗАД")
        note2 = Puzzle(800, 600, "note", "ЧСЙУЖ = ПРАВДА")
        self.puzzles.add(note1, note2)
        self.all_sprites.add(note1, note2)
        
        # Шифр Цезаря
        caesar = Puzzle(SCREEN_WIDTH//2, SCREEN_HEIGHT//2, "caesar", "ЧСЙУЖ")
        self.puzzles.add(caesar)
        self.all_sprites.add(caesar)
        
        # Лестницы
        stairs_down = Stairs(100, SCREEN_HEIGHT - 100, 2, "down")
        stairs_up = Stairs(SCREEN_WIDTH - 100, 100, 4, "up")
        self.stairs.add(stairs_down, stairs_up)
        self.all_sprites.add(stairs_down, stairs_up)
        
    def create_floor4(self):
        # Таблетки: 2 белых, 3 красных
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "white")
            self.items.add(p)
            self.all_sprites.add(p)
        for _ in range(3):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            p = Pill(x, y, "red")
            self.items.add(p)
            self.all_sprites.add(p)
        
        # Тени (5 штук)
        for _ in range(5):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            s = Shadow(x, y, self.player)
            self.shadows.add(s)
            self.all_sprites.add(s)
        
        # Медсёстры (2 штуки)
        for _ in range(2):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            n = Nurse(x, y, self.player)
            self.nurses.add(n)
            self.all_sprites.add(n)
        
        # Лица в стенах (3 штуки)
        for _ in range(3):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            f = Face(x, y, self.player)
            self.faces.add(f)
            self.all_sprites.add(f)
        
        # Ребёнок
        child = Child(SCREEN_WIDTH//2, SCREEN_HEIGHT//2, self.player)
        self.children.add(child)
        self.all_sprites.add(child)
        
        # Записки
        note1 = Puzzle(200, 200, "note", "ТЫ УЖЕ МЁРТВ")
        note2 = Puzzle(800, 600, "note", "ДЕНИС УМЕР 7 МИНУТ НАЗАД")
        self.puzzles.add(note1, note2)
        self.all_sprites.add(note1, note2)
        
        # Цветовой шифр
        color_puzzle = Puzzle(SCREEN_WIDTH//2, SCREEN_HEIGHT//2, "color")
        self.puzzles.add(color_puzzle)
        self.all_sprites.add(color_puzzle)
        
        # Лестницы
        stairs_down = Stairs(100, SCREEN_HEIGHT - 100, 3, "down")
        stairs_up = Stairs(SCREEN_WIDTH - 100, 100, 5, "up")
        self.stairs.add(stairs_down, stairs_up)
        self.all_sprites.add(stairs_down, stairs_up)
        
    def create_attic(self):
        # Комната босса
        room_x = SCREEN_WIDTH//2 - 200
        room_y = SCREEN_HEIGHT//2 - 200
        for x in range(room_x, room_x + 400, TILE_SIZE):
            w = Wall(x, room_y)
            self.walls.add(w)
            self.all_sprites.add(w)
            w = Wall(x, room_y + 400 - TILE_SIZE)
            self.walls.add(w)
            self.all_sprites.add(w)
        for y in range(room_y, room_y + 400, TILE_SIZE):
            w = Wall(room_x, y)
            self.walls.add(w)
            self.all_sprites.add(w)
            w = Wall(room_x + 400 - TILE_SIZE, y)
            self.walls.add(w)
            self.all_sprites.add(w)
        
        # Босс
        self.boss = Boss(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 100, self.player)
        self.all_sprites.add(self.boss)
        
        # Записка
        note = Puzzle(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 100, "note", "ПРОСТИ МЕНЯ, СЫНОК...")
        self.puzzles.add(note)
        self.all_sprites.add(note)
        
        # Лестница вниз
        stairs_down = Stairs(room_x + 50, room_y + 350, 4, "down")
        self.stairs.add(stairs_down)
        self.all_sprites.add(stairs_down)
        
    def show_message(self, msg):
        self.message = msg
        self.message_timer = 120
        
    def can_go_to_next_level(self, next_level):
        """Проверяет, можно ли перейти на следующий уровень"""
        
        # На этаже 0 - всегда можно (обучение)
        if self.level == 0:
            return True
            
        # На этаже 1 - нужно решить дверь с кодом
        if self.level == 1:
            for puzzle in self.puzzles:
                if puzzle.puzzle_type == "door" and not puzzle.solved:
                    return False
            return True
            
        # На этаже 3 - нужно решить шифр Цезаря
        if self.level == 3:
            for puzzle in self.puzzles:
                if puzzle.puzzle_type == "caesar" and not puzzle.solved:
                    return False
            return True
            
        # На этаже 4 - нужно решить цветовой шифр
        if self.level == 4:
            for puzzle in self.puzzles:
                if puzzle.puzzle_type == "color" and not puzzle.solved:
                    return False
            return True
            
        # Для перехода вниз (на предыдущий этаж) - всегда можно
        if next_level < self.level:
            return True
            
        # Для остальных этажей
        return True
        
    def handle_events(self):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                
        
            result = self.puzzle_ui.handle_event(event)
            if result == "solved":
                self.show_message("Головоломка решена!")
                self.puzzle_ui.active = False
                self.puzzle_ui.puzzle = None
            elif result == "wrong":
                self.show_message("Неправильно!")
                
            if self.puzzle_ui.active:
                return
                
            if self.boss_dialogue:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.boss.select_option(-1)
                    elif event.key == pygame.K_DOWN:
                        self.boss.select_option(1)
                    elif event.key == pygame.K_RETURN:
                        if not self.boss.choose_option():
                            self.boss_dialogue = False
                            self.final_choice = True
                return
                
            if self.final_choice:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.choice_selected = (self.choice_selected - 1) % 3
                    elif event.key == pygame.K_DOWN:
                        self.choice_selected = (self.choice_selected + 1) % 3
                    elif event.key == pygame.K_RETURN:
                        self.final_choice = False
                        endings = ["jump", "stay", "truth"]
                        self.ending.show(endings[self.choice_selected])
                        self.state = "menu"
                return
                
            if self.state == "playing":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.state = "menu"
                    elif event.key == pygame.K_e:
                        self.interact()
                        
    def interact(self):
        # Проверяем головоломки
        for puzzle in self.puzzles:
            if self.player.rect.colliderect(puzzle.rect):
                if not puzzle.solved:
                    self.puzzle_ui.activate(puzzle)
                return
                
        # Проверяем босса
        if self.boss and self.player.rect.colliderect(self.boss.rect):
            if not self.boss.dialogue_finished and not self.final_choice:
                self.boss.start_dialogue()
                self.boss_dialogue = True
            return
                
        # Проверяем лестницы с условиями прохождения
        for stairs in self.stairs:
            if self.player.rect.colliderect(stairs.rect):
                # Проверяем условия для перехода на следующий этаж
                if self.can_go_to_next_level(stairs.next):
                    self.load_level(stairs.next)
                    self.camera.update(self.player)
                    return
                else:
                    self.show_message("Сначала реши все головоломки на этом этаже!")
                    return
                    
        self.show_message("Подойди к объекту и нажми E")
                
    def update(self):
        if self.state == "playing" and self.player:
            keys = pygame.key.get_pressed()
            
            dx = dy = 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx = -self.player.speed
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx = self.player.speed
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                dy = -self.player.speed
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                dy = self.player.speed
                
            self.player.move(dx, dy, self.walls)
            self.player.update(dx, dy)
            
            self.camera.update(self.player)
            
            # Обновляем монстров
            self.items.update()
            self.shadows.update(self.walls)
            self.nurses.update(self.walls)
            self.faces.update(self.walls)
            self.lifters.update(self.walls)
            self.children.update(self.walls)
            
            if self.boss:
                self.boss.update()
                # Только если диалог не активен, босс наносит урон при касании
                if not self.boss.dialogue_active and not self.final_choice:
                    if self.player.rect.colliderect(self.boss.rect):
                        self.player.take_damage(BOSS_DAMAGE)
            
            # Сбор таблеток
            hits = pygame.sprite.spritecollide(self.player, self.items, True)
            for pill in hits:
                boost = self.player.collect_pill(pill.pill_type)
                effect = PILL_TYPES[pill.pill_type]["effect"]
                self.show_message(f"{effect}!")
                
            # Падение рассудка
            self.player.sanity = max(0, self.player.sanity - SANITY_DRAIN)
                
            # Смерть
            if self.player.sanity <= 0:
                self.player.deaths += 1
                self.player.sanity = START_SANITY
                self.load_level(self.level)
                self.show_message(f"СМЕРТЬ #{self.player.deaths}")
                
            if self.message_timer > 0:
                self.message_timer -= 1
                
    def draw(self):
        if self.state == "menu":
            if self.menu.run() == "start":
                self.state = "playing"
                self.level = 0
                self.load_level(0)
                
        elif self.state == "playing":
            self.screen.fill(BLACK)
            
            # Рисуем спрайты с камерой
            for sprite in self.all_sprites:
                self.screen.blit(sprite.image, self.camera.apply(sprite))
                
            # Рисуем слёзы босса
            if self.boss:
                self.boss.draw_tears(self.screen, self.camera)
                
            if self.player:
                self.player.draw_ui(self.screen)
                
            if self.message_timer > 0:
                font = pygame.font.Font(None, 36)
                text = font.render(self.message, True, YELLOW)
                text_rect = text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
                self.screen.blit(text, text_rect)
                
            if self.boss_dialogue and self.boss:
                self.boss.draw_dialogue(self.screen)
                
            if self.final_choice:
                overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
                overlay.set_alpha(200)
                overlay.fill(BLACK)
                self.screen.blit(overlay, (0, 0))
                font = pygame.font.Font(None, 48)
                title = font.render("СДЕЛАЙ ВЫБОР", True, WHITE)
                title_rect = title.get_rect(center=(SCREEN_WIDTH//2, 250))
                self.screen.blit(title, title_rect)
                for i, opt in enumerate(self.choice_options):
                    color = RED if i == self.choice_selected else WHITE
                    text = font.render(opt, True, color)
                    text_rect = text.get_rect(center=(SCREEN_WIDTH//2, 380 + i * 60))
                    self.screen.blit(text, text_rect)
                    
            # Рисуем UI головоломок
            self.puzzle_ui.draw()
                
            pygame.display.flip()
            
        self.clock.tick(FPS)
        
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    Game().run()