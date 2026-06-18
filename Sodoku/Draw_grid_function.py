import pygame
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY  = (180, 180, 180)
Darker_PINK = (255, 157, 237)
PINK = (255, 220, 249)
ROWS, COLS = 9, 9
CELL_SIZE = 450 // COLS

def draw_grid(surface, grid=None, selected=None, solved_grid=None):
    surface.fill(WHITE) # background color

    # draw 10 lines (0..9) horizontally and vertically
    for i in range(ROWS + 1):
        # every 3rd line thicker (for 3x3 boxes)
        if i % 3 == 0:
            thickness = 3
            color = BLACK
        else:
            thickness = 1
            color = GRAY

        # horizontal line
        pygame.draw.line(
            surface,
            color,
            (0, i * CELL_SIZE),
            (450, i * CELL_SIZE),
            thickness
        )

        # vertical line
        pygame.draw.line(
            surface,
            color,
            (i * CELL_SIZE, 0),
            (i * CELL_SIZE, 450),
            thickness
        )

    # Draw numbers and highlight selected cell
    if grid:
        font = pygame.font.SysFont(None, 36)
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] != 0:
                    # Check if this number was solved
                    is_solved = solved_grid and solved_grid[row][col]
                    text_color = PINK if is_solved else BLACK
                    text = font.render(str(grid[row][col]), True, text_color)
                    x = col * CELL_SIZE + CELL_SIZE // 2 - text.get_width() // 2
                    y = row * CELL_SIZE + CELL_SIZE // 2 - text.get_height() // 2
                    surface.blit(text, (x, y))
                
                # Highlight selected cell
                if selected and selected == (row, col):
                    pygame.draw.rect(surface, Darker_PINK, (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE), 3)

