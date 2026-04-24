"""Search a 2D Matrix.

Search a target value in an m x n row-wise sorted matrix where each row's first
element is greater than the previous row's last element.

Time Complexity: O(log(m * n))
Space Complexity: O(1)
"""

from typing import List


def search_matrix(matrix: List[List[int]], target: int) -> bool:
    if not matrix or not matrix[0]:
        return False
    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1

    while left <= right:
        mid = (left + right) // 2
        val = matrix[mid // cols][mid % cols]
        if val == target:
            return True
        if val < target:
            left = mid + 1
        else:
            right = mid - 1
    return False


if __name__ == "__main__":
    mat = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert search_matrix(mat, 3) is True
    assert search_matrix(mat, 13) is False
    print("Search 2D matrix passed.")
