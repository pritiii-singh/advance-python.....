"""
Project 190: 5x5 Minesweeper Mini
Concepts: 2D array coordinates, neighbor counting, game grid uncover.
"""
import random

SIZE = 5

def main():
    mines = {(1, 2), (3, 3), (0, 4)}
    board = [["?" for _ in range(SIZE)] for _ in range(SIZE)]

    print("=== MINESWEEPER MINI (5x5) ===")
    print("Coordinates are row (0-4) and column (0-4).")

    revealed = 0
    safe_cells = (SIZE * SIZE) - len(mines)

    while revealed < safe_cells:
        print("\n  0 1 2 3 4")
        for r_idx, row in enumerate(board):
            print(f"{r_idx} " + " ".join(row))

        try:
            r = int(input("Enter row: "))
            c = int(input("Enter col: "))
        except ValueError:
            continue

        if (r, c) in mines:
            print("[BOOM] BOOM! You stepped on a mine! Game Over.")
            return

        # Count adjacent mines
        adj = sum(1 for dr in [-1,0,1] for dc in [-1,0,1] if (r+dr, c+dc) in mines)
        board[r][c] = str(adj)
        revealed += 1

    print("[WINNER] You uncovered all safe squares! You Win!")

if __name__ == "__main__":
    main()
