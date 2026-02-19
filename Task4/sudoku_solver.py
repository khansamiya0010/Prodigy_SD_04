# Sudoku Solver using Backtracking

def print_grid(grid, title):
    print(f"\n{title}\n")
    for row in grid:
        print(" ".join(str(num) for num in row))


def find_empty(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j
    return None


def is_valid(grid, row, col, num):
    # Check row
    if num in grid[row]:
        return False

    # Check column
    for i in range(9):
        if grid[i][col] == num:
            return False

    # Check 3x3 box
    box_x = (col // 3) * 3
    box_y = (row // 3) * 3

    for i in range(box_y, box_y + 3):
        for j in range(box_x, box_x + 3):
            if grid[i][j] == num:
                return False

    return True


def solve_sudoku(grid):
    find = find_empty(grid)
    if not find:
        return True

    row, col = find

    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num

            if solve_sudoku(grid):
                return True

            grid[row][col] = 0

    return False


# Sample Sudoku Puzzle (0 means empty)
sudoku_grid = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

# Print original grid
print_grid(sudoku_grid, "Original Sudoku Grid:")

# Solve and print result
if solve_sudoku(sudoku_grid):
    print_grid(sudoku_grid, "Solved Sudoku Grid:")
else:
    print("No solution exists.")
