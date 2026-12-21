"""
Project 180: Procedural Fractal Tree Visualizer (Text/Turtle)
Concepts: recursion, tree depth, branching structure.
"""
def print_text_tree(branch_len, level=0):
    if branch_len > 1:
        indent = "  " * level
        print(f"{indent}└── Branch (Length: {branch_len})")
        print_text_tree(branch_len - 2, level + 1)
        print_text_tree(branch_len - 2, level + 1)

def main():
    print("=== PROCEDURAL FRACTAL TREE VISUALIZER ===")
    print("Simulating binary recursive tree structure:")
    print_text_tree(branch_len=7)

if __name__ == "__main__":
    main()
