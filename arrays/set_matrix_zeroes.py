"""Set Matrix Zeroes.

If an element in an m x n matrix is 0, set its entire row and column to 0 in-place.

Time Complexity: O(m * n)
Space Complexity: O(1)
"""

from typing import List


def set_zeroes(matrix: List[List[int]]) -> List[List[int]]:
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][c] == 0 for c in range(cols))
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))

    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = 0
                matrix[0][c] = 0

    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0

    if first_row_zero:
        for c in range(cols):
            matrix[0][c] = 0
    if first_col_zero:
        for r in range(rows):
            matrix[r][0] = 0

    return matrix


if __name__ == "__main__":
    mat = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    assert set_zeroes(mat) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    mat2 = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    assert set_zeroes(mat2) == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
    print("Set matrix zeroes passed.")
