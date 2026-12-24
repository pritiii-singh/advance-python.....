"""
Project 185: Text Grid Snake Game Simulation
Concepts: 2D coordinates, snake body queue, collision checks.
"""
import random

WIDTH, HEIGHT = 10, 6

def render(snake, food):
    grid = [["." for _ in range(WIDTH)] for _ in range(HEIGHT)]
    fx, fy = food
    grid[fy][fx] = "*"
    for idx, (sx, sy) in enumerate(snake):
        grid[sy][sx] = "O" if idx == 0 else "o"

    print("+" + "-" * WIDTH + "+")
    for row in grid:
        print("|" + "".join(row) + "|")
    print("+" + "-" * WIDTH + "+")

def main():
    print("=== TEXT SNAKE SIMULATION ===")
    snake = [(3, 2), (2, 2), (1, 2)]
    food = (7, 4)
    render(snake, food)
    print("Snake Head: O, Body: o, Food: *")

if __name__ == "__main__":
    main()
