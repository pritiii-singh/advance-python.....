"""
Project 147: 2D Matrix Math Helper
Concepts: nested lists, matrix addition, transposition, 2x2 determinant.
"""
def print_matrix(m, name="Matrix"):
    print(f"\n{name}:")
    for row in m:
        print("  [ " + " ".join(f"{val:>4}" for val in row) + " ]")

def transpose(m):
    return [[m[j][i] for j in range(len(m))] for i in range(len(m[0]))]

def add_matrices(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]

def det_2x2(m):
    return (m[0][0] * m[1][1]) - (m[0][1] * m[1][0])

def main():
    print("=== 2D MATRIX MATH HELPER ===")
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]

    print_matrix(A, "Matrix A")
    print_matrix(B, "Matrix B")

    print_matrix(add_matrices(A, B), "A + B (Addition)")
    print_matrix(transpose(A), "A^T (Transpose of A)")
    print(f"\nDeterminant of A: det(A) = (1*4 - 2*3) = {det_2x2(A)}")

if __name__ == "__main__":
    main()
