"""Pacific Atlantic Water Flow.

Find all cells from which rainwater can flow to both the Pacific (top/left)
and Atlantic (bottom/right) oceans.

Time Complexity: O(m * n)
Space Complexity: O(m * n)
"""

from typing import List, Set, Tuple


def pacific_atlantic(heights: List[List[int]]) -> List[List[int]]:
    if not heights or not heights[0]:
        return []
    rows, cols = len(heights), len(heights[0])

    def dfs(r: int, c: int, visited: Set[Tuple[int, int]]) -> None:
        visited.add((r, c))
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and (nr, nc) not in visited
                and heights[nr][nc] >= heights[r][c]
            ):
                dfs(nr, nc, visited)

    pacific: Set[Tuple[int, int]] = set()
    atlantic: Set[Tuple[int, int]] = set()

    for r in range(rows):
        dfs(r, 0, pacific)
        dfs(r, cols - 1, atlantic)
    for c in range(cols):
        dfs(0, c, pacific)
        dfs(rows - 1, c, atlantic)

    return sorted([r, c] for r, c in (pacific & atlantic))


if __name__ == "__main__":
    grid = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4],
    ]
    assert pacific_atlantic(grid) == [
        [0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]
    ]
    print("Pacific Atlantic water flow passed.")
