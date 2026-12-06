"""
Project 150: Connect Four (CLI Edition)
Concepts: 2D grid matrix, gravity column mechanics, 4-in-a-row direction checks.
"""
ROWS = 6
COLS = 7

def create_board():
    return [["." for _ in range(COLS)] for _ in range(ROWS)]

def print_board(board):
    print("\n 1 2 3 4 5 6 7")
    print("---------------")
    for r in board:
        print(" " + " ".join(r))
    print("---------------")

def drop_piece(board, col, piece):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == ".":
            board[r][col] = piece
            return r
    return -1

def check_win(board, piece):
    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c+i] == piece for i in range(4)): return True
    # Vertical
    for r in range(ROWS - 3):
        for c in range(COLS):
            if all(board[r+i][c] == piece for i in range(4)): return True
    # Positive diagonal
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r+i][c+i] == piece for i in range(4)): return True
    # Negative diagonal
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r-i][c+i] == piece for i in range(4)): return True
    return False

def main():
    board = create_board()
    turn = "X"
    moves = 0

    print("=== CONNECT FOUR ===")
    while moves < ROWS * COLS:
        print_board(board)
        col_str = input(f"Player {turn}, choose column (1-7): ").strip()
        if not (col_str.isdigit() and 1 <= int(col_str) <= 7):
            print("Invalid column.")
            continue
        col = int(col_str) - 1
        row = drop_piece(board, col, turn)
        if row == -1:
            print("Column full! Pick another.")
            continue

        moves += 1
        if check_win(board, turn):
            print_board(board)
            print(f"[SUCCESS] PLAYER {turn} WINS THE GAME!")
            return

        turn = "O" if turn == "X" else "X"

    print_board(board)
    print("Game ended in a tie!")

if __name__ == "__main__":
    main()
