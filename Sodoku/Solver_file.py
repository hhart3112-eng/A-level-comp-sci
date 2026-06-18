def solve_sudoku(grid, solved_grid=None):
    """Solve sudoku and track which cells were filled by solver"""
    if solved_grid is None:
        solved_grid = [[False for _ in range(9)] for _ in range(9)]
    
    # Mark which cells have values before solving
    original = [[grid[r][c] != 0 for c in range(9)] for r in range(9)]
    
    if solve(grid):
        # Mark solved cells
        for r in range(9):
            for c in range(9):
                if not original[r][c]:
                    solved_grid[r][c] = True
        return True, solved_grid
    else:
        print("No solution exists")
        return False, solved_grid


def find_empty(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None


def valid(grid, num, row, col):
    # Check row
    if num in grid[row]:
        return False
    
    # Check column
    for r in range(9):
        if grid[r][col] == num:
            return False
    
    # Check 3×3 box
    box_r = (row // 3) * 3
    box_c = (col // 3) * 3
    for r in range(box_r, box_r + 3):
        for c in range(box_c, box_c + 3):
            if grid[r][c] == num:
                return False
    
    return True


def solve(grid):
    empty = find_empty(grid)
    if not empty:
        return True  # solved
    
    row, col = empty
    
    for num in range(1, 10):
        if valid(grid, num, row, col):
            grid[row][col] = num
            
            if solve(grid):
                return True
            
            grid[row][col] = 0  # backtrack
    
    return False