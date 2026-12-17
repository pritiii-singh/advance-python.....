"""
Project 172: 9x9 Sudoku Board Validator
Concepts: 2D array slicing, set uniqueness, subgrid checks.
"""
VALID_GRID = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9]
]

def is_valid_sudoku(grid):
    required = set(range(1, 10))
    # Rows
    for r in grid:
        if set(r) != required: return False
    # Columns
    for c in range(9):
        if set(grid[r][c] for r in range(9)) != required: return False
    # 3x3 Subgrids
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            subgrid = {grid[r+i][c+j] for i in range(3) for j in range(3)}
            if subgrid != required: return False
    return True

def main():
    print("=== SUDOKU GRID VALIDATOR ===")
    valid = is_valid_sudoku(VALID_GRID)
    print(f"Grid Validation Result: {'VALID [OK]' if valid else 'INVALID [X]'}")

if __name__ == "__main__":
    main()
