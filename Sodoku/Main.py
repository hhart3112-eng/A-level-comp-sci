import pygame
from Draw_grid_function import draw_grid
from Solver_file import solve_sudoku

pygame.init()

# --- setup ---
WIDTH, HEIGHT = 700, 700          
ROWS, COLS = 9, 9
CELL_SIZE = 450 // COLS

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku Grid")

# --- colors and constants ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY  = (180, 180, 180)
BLUE = (0, 0, 255)
PINK = (255, 220, 249)

# --- button ---
BUTTON_X = 500
BUTTON_Y = 200
BUTTON_WIDTH = 150
BUTTON_HEIGHT = 50

# --- sudoku grid ---
grid = [[0 for _ in range(9)] for _ in range(9)]
selected = None
recorded_grid = None
solved_grid = [[False for _ in range(9)] for _ in range(9)]

def main():
    global selected, solved_grid
    clock = pygame.time.Clock()
    running = True

    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    x, y = event.pos
                    if 0 <= x < 450 and 0 <= y < 450:
                        col = x // CELL_SIZE
                        row = y // CELL_SIZE
                        selected = (row, col)
                    elif BUTTON_X <= x <= BUTTON_X + BUTTON_WIDTH and BUTTON_Y <= y <= BUTTON_Y + BUTTON_HEIGHT:
                        recorded_grid = [row[:] for row in grid]
                        success, solved_grid = solve_sudoku(recorded_grid, solved_grid)
                        if success:
                            # Update grid with solution
                            for r in range(9):
                                for c in range(9):
                                    grid[r][c] = recorded_grid[r][c]
            elif event.type == pygame.KEYDOWN:
                if selected:
                    row, col = selected
                    if event.key == pygame.K_BACKSPACE:
                        grid[row][col] = 0
                    elif pygame.K_1 <= event.key <= pygame.K_9:
                        num = event.key - pygame.K_0
                        grid[row][col] = num

        draw_grid(WIN, grid, selected, solved_grid)
        
        # Draw button
        pygame.draw.rect(WIN, PINK, (BUTTON_X, BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT))
        font = pygame.font.SysFont(None, 36)
        text = font.render("Record Grid", True, WHITE)
        text_x = BUTTON_X + (BUTTON_WIDTH - text.get_width()) // 2
        text_y = BUTTON_Y + (BUTTON_HEIGHT - text.get_height()) // 2
        WIN.blit(text, (text_x, text_y))
        
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
