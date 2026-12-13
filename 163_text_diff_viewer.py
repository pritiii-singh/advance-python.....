"""
Project 163: Text Diff Comparison Tool
Concepts: difflib module, line by line difference visualization.
"""
import difflib

TEXT_A = """Line 1: Initialize database
Line 2: Connect to server
Line 3: Execute query
Line 4: Close connection"""

TEXT_B = """Line 1: Initialize database
Line 2: Connect to secure server
Line 3: Execute optimized query
Line 5: Send notifications
Line 4: Close connection"""

def main():
    print("=== TEXT DIFF COMPARATOR ===")
    diff = difflib.unified_diff(
        TEXT_A.splitlines(),
        TEXT_B.splitlines(),
        fromfile="Original.txt",
        tofile="Modified.txt",
        lineterm=""
    )
    print("\nDifferences:")
    for line in diff:
        print(line)

if __name__ == "__main__":
    main()
