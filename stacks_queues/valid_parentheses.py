"""Valid Parentheses.

Check if a string of brackets '()[]{}' is properly balanced and nested.

Time Complexity: O(n)
Space Complexity: O(n)
"""


def is_valid_parentheses(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


if __name__ == "__main__":
    assert is_valid_parentheses("()[]{}") is True
    assert is_valid_parentheses("([{}])") is True
    assert is_valid_parentheses("(]") is False
    assert is_valid_parentheses("(((") is False
    print("Valid parentheses passed.")
