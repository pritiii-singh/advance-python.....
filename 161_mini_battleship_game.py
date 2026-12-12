"""
Project 161: Battleship Mini Game
Concepts: 2D coordinate lists, game turns, hits and misses tracking.
"""
import random

SIZE = 5

def main():
    board = [["~" for _ in range(SIZE)] for _ in range(SIZE)]
    ship_r = random.randint(0, SIZE - 1)
    ship_c = random.randint(0, SIZE - 1)
    shots_left = 6

    print("=== BATTLESHIP MINI ===")
    print(f"Sink the hidden enemy ship on the {SIZE}x{SIZE} grid! You have {shots_left} torpedoes.")

    while shots_left > 0:
        print("\n  " + " ".join(str(i) for i in range(SIZE)))
        for r_idx, row in enumerate(board):
            print(f"{r_idx} " + " ".join(row))

        try:
            r = int(input(f"\nTorpedo #{7 - shots_left} Row (0-4): "))
            c = int(input(f"Torpedo #{7 - shots_left} Col (0-4): "))
        except ValueError:
            print("Invalid input.")
            continue

        if not (0 <= r < SIZE and 0 <= c < SIZE):
            print("Coordinates out of bounds.")
            continue

        if board[r][c] in ["X", "O"]:
            print("You already fired at that coordinate!")
            continue

        shots_left -= 1
        if r == ship_r and c == ship_c:
            board[r][c] = "[BOOM]"
            print("\n[HIT] DIRECT HIT! ENEMY BATTLESHIP DESTROYED! YOU WIN!")
            return
        else:
            board[r][c] = "O"
            print(f"[SPLASH] Splash! Missed. {shots_left} shots left.")

    print(f"\n[GAME OVER] Out of ammo! The ship was located at ({ship_r}, {ship_c}).")

if __name__ == "__main__":
    main()
