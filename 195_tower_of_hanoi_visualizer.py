"""
Project 195: Tower of Hanoi Puzzle Visualizer
Concepts: recursive algorithms, stack data structures, visual peg display.
"""
def hanoi(n, source, target, auxiliary, pegs):
    if n > 0:
        hanoi(n - 1, source, auxiliary, target, pegs)
        disk = pegs[source].pop()
        pegs[target].append(disk)
        print(f"Move disk {disk} from {source} -> {target}")
        print(f"  Peg A: {pegs['A']}, Peg B: {pegs['B']}, Peg C: {pegs['C']}")
        hanoi(n - 1, auxiliary, target, source, pegs)

def main():
    print("=== TOWER OF HANOI (3 DISKS) ===")
    pegs = {'A': [3, 2, 1], 'B': [], 'C': []}
    print(f"Initial: {pegs}")
    hanoi(3, 'A', 'C', 'B', pegs)
    print("Finished! All disks transferred successfully.")

if __name__ == "__main__":
    main()
