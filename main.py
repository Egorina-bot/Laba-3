import pygame
import random
import sys

# Инициализация Pygame
pygame.init()

# Константы
WINDOW_SIZE = 400
GRID_SIZE = 4
CELL_SIZE = WINDOW_SIZE // GRID_SIZE
FPS = 30

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (100, 150, 255)
RED = (255, 100, 100)


class Puzzle15:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
        pygame.display.set_caption("Пятнашки")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 24)

        self.reset_game()

    def reset_game(self):
        """Начать новую игру"""
        # Создаем упорядоченную доску
        self.board = [[i * GRID_SIZE + j + 1 for j in range(GRID_SIZE)] for i in range(GRID_SIZE)]
        self.board[GRID_SIZE - 1][GRID_SIZE - 1] = 0  # Пустая клетка

        # Перемешиваем
        self.shuffle_board()
        self.moves = 0
        self.solved = False

    def shuffle_board(self):
        """Перемешивание доски"""
        # Делаем случайные ходы для перемешивания
        for _ in range(1000):
            empty_pos = self.find_empty()
            moves = self.get_possible_moves(empty_pos)
            if moves:
                move = random.choice(moves)
                self.swap(empty_pos, move)

    def find_empty(self):
        """Найти позицию пустой клетки"""
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if self.board[i][j] == 0:
                    return (i, j)
        return None

    def get_possible_moves(self, pos):
        """Получить возможные ходы для пустой клетки"""
        i, j = pos
        moves = []
        # Вверх, вниз, влево, вправо
        if i > 0:
            moves.append((i - 1, j))
        if i < GRID_SIZE - 1:
            moves.append((i + 1, j))
        if j > 0:
            moves.append((i, j - 1))
        if j < GRID_SIZE - 1:
            moves.append((i, j + 1))
        return moves

    def swap(self, pos1, pos2):
        """Поменять местами две клетки"""
        i1, j1 = pos1
        i2, j2 = pos2
        self.board[i1][j1], self.board[i2][j2] = self.board[i2][j2], self.board[i1][j1]

    def move(self, pos):
        """Попытаться сделать ход"""
        empty_pos = self.find_empty()
        if pos in self.get_possible_moves(empty_pos):
            self.swap(empty_pos, pos)
            self.moves += 1
            self.check_solved()
            return True
        return False

    def check_solved(self):
        """Проверить, решена ли головоломка"""
        expected = 1
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if i == GRID_SIZE - 1 and j == GRID_SIZE - 1:
                    if self.board[i][j] != 0:
                        self.solved = False
                        return
                elif self.board[i][j] != expected:
                    self.solved = False
                    return
                expected += 1
        self.solved = True

    def handle_click(self, pos):
        """Обработка клика мыши"""
        if self.solved:
            return

        x, y = pos
        if x < WINDOW_SIZE and y < WINDOW_SIZE:
            grid_x = x // CELL_SIZE
            grid_y = y // CELL_SIZE
            self.move((grid_y, grid_x))

    def draw(self):
        """Отрисовка игры"""
        self.screen.fill(WHITE)

        # Рисуем сетку и клетки
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                x = j * CELL_SIZE
                y = i * CELL_SIZE
                value = self.board[i][j]

                if value != 0:
                    # Рисуем клетку с числом
                    if self.solved and value == (i * GRID_SIZE + j + 1):
                        color = RED
                    else:
                        color = BLUE

                    pygame.draw.rect(self.screen, color, (x, y, CELL_SIZE - 2, CELL_SIZE - 2))
                    pygame.draw.rect(self.screen, BLACK, (x, y, CELL_SIZE - 2, CELL_SIZE - 2), 2)

                    # Рисуем число
                    text = self.font.render(str(value), True, WHITE)
                    text_rect = text.get_rect(center=(x + CELL_SIZE // 2, y + CELL_SIZE // 2))
                    self.screen.blit(text, text_rect)
                else:
                    # Пустая клетка
                    pygame.draw.rect(self.screen, GRAY, (x, y, CELL_SIZE - 2, CELL_SIZE - 2))
                    pygame.draw.rect(self.screen, BLACK, (x, y, CELL_SIZE - 2, CELL_SIZE - 2), 2)

        # Если головоломка решена, показываем сообщение
        if self.solved:
            text = self.small_font.render("ПОЗДРАВЛЯЮ! ВЫ ВЫИГРАЛИ!", True, RED)
            text_rect = text.get_rect(center=(WINDOW_SIZE // 2, WINDOW_SIZE - 30))
            self.screen.blit(text, text_rect)

        # Показываем количество ходов
        moves_text = self.small_font.render(f"Ходы: {self.moves}", True, BLACK)
        self.screen.blit(moves_text, (10, WINDOW_SIZE - 25))

        pygame.display.flip()

    def run(self):
        """Основной игровой цикл"""
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Левая кнопка мыши
                        self.handle_click(event.pos)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:  # Клавиша R для перезапуска
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:  # ESC для выхода
                        running = False

            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Puzzle15()
    game.run()