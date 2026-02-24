"""Rotate Image (90 Degrees Clockwise).

Rotate an n x n 2D matrix 90 degrees clockwise in-place via transpose + row reverse.

Time Complexity: O(n^2)
Space Complexity: O(1)
"""

from typing import List


def rotate_matrix(matrix: List[List[int]]) -> List[List[int]]:
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()
    return matrix


if __name__ == "__main__":
    mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert rotate_matrix(mat) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    print("Rotated 3x3 matrix:", mat)
