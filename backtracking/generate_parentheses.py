"""Generate Parentheses.

Generate all well-formed combinations of n pairs of parentheses.

Time Complexity: O(4^n / sqrt(n)) (nth Catalan number)
Space Complexity: O(n)
"""

from typing import List


def generate_parenthesis(n: int) -> List[str]:
    result: List[str] = []
    current: List[str] = []

    def backtrack(open_cnt: int, close_cnt: int) -> None:
        if len(current) == 2 * n:
            result.append("".join(current))
            return
        if open_cnt < n:
            current.append("(")
            backtrack(open_cnt + 1, close_cnt)
            current.pop()
        if close_cnt < open_cnt:
            current.append(")")
            backtrack(open_cnt, close_cnt + 1)
            current.pop()

    backtrack(0, 0)
    return result


if __name__ == "__main__":
    assert generate_parenthesis(3) == [
        "((()))", "(()())", "(())()", "()(())", "()()()"
    ]
    assert generate_parenthesis(1) == ["()"]
    print("Generate parentheses passed.")
