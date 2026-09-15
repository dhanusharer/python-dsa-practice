"""N-Queens Problem.

Place n queens on an n x n chessboard so that no two queens attack each other.

Time Complexity: O(n!)
Space Complexity: O(n)
"""

from typing import List, Set


def solve_n_queens(n: int) -> List[List[str]]:
    solutions: List[List[str]] = []
    cols: Set[int] = set()
    diag1: Set[int] = set()  # r - c
    diag2: Set[int] = set()  # r + c
    queens: List[int] = [-1] * n

    def backtrack(row: int) -> None:
        if row == n:
            board = ["." * col + "Q" + "." * (n - col - 1) for col in queens]
            solutions.append(board)
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            queens[row] = col
            backtrack(row + 1)
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return solutions


if __name__ == "__main__":
    assert len(solve_n_queens(4)) == 2
    assert len(solve_n_queens(8)) == 92
    print("N-Queens passed (8-Queens solutions:", len(solve_n_queens(8)), ")")
