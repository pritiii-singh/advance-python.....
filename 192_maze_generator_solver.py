"""
Project 192: 2D Maze Generator & DFS Path Solver
Concepts: Depth-First Search (DFS), stack backtracking, 2D grid pathfinding.
"""
MAZE = [
    ["S", ".", "#", ".", "."],
    ["#", ".", "#", ".", "#"],
    [".", ".", ".", ".", "."],
    [".", "#", "#", "#", "."],
    [".", ".", ".", "#", "E"]
]

def solve_dfs(grid, r=0, c=0, visited=None):
    if visited is None: visited = set()
    if (r, c) == (4, 4): return [(r, c)]
    visited.add((r, c))

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 5 and 0 <= nc < 5 and grid[nr][nc] != "#" and (nr, nc) not in visited:
            path = solve_dfs(grid, nr, nc, visited)
            if path:
                return [(r, c)] + path
    return None

def main():
    print("=== MAZE DFS SOLVER ===")
    print("Maze Grid (S=Start, E=Exit, #=Wall):")
    for row in MAZE: print(" ".join(row))

    path = solve_dfs(MAZE)
    print(f"\nFound Solution Path ({len(path)} steps):")
    print(path)

if __name__ == "__main__":
    main()
