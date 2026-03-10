"""String to Integer (atoi).

Parse a signed 32-bit integer from a string, clamping to [-2^31, 2^31 - 1].

Time Complexity: O(n)
Space Complexity: O(1)
"""


def my_atoi(s: str) -> int:
    int_min, int_max = -(2**31), 2**31 - 1
    i = 0
    n = len(s)

    while i < n and s[i] == " ":
        i += 1
    if i == n:
        return 0

    sign = 1
    if s[i] in ("+", "-"):
        sign = -1 if s[i] == "-" else 1
        i += 1

    result = 0
    while i < n and s[i].isdigit():
        result = result * 10 + (ord(s[i]) - ord("0"))
        i += 1

    result *= sign
    return max(int_min, min(int_max, result))


if __name__ == "__main__":
    assert my_atoi("42") == 42
    assert my_atoi("   -042") == -42
    assert my_atoi("1337c0d3") == 1337
    assert my_atoi("-91283472332") == -(2**31)
    print("atoi checks passed.")
