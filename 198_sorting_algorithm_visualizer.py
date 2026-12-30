"""
Project 198: Sorting Algorithm Step-by-Step Visualizer
Concepts: Bubble sort, Selection sort, array swaps, time complexity.
"""
def bubble_sort_visual(arr):
    a = list(arr)
    n = len(a)
    print(f"Initial: {a}")
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                print(f"Swap {a[j]} <-> {a[j+1]}: {a}")
    print(f"Sorted:  {a}")

def main():
    print("=== BUBBLE SORT VISUALIZER ===")
    numbers = [64, 25, 12, 22, 11]
    bubble_sort_visual(numbers)

if __name__ == "__main__":
    main()
