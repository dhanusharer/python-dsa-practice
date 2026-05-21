"""Daily Temperatures.

For each day, compute how many days you must wait until a warmer temperature.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def daily_temperatures(temperatures: List[int]) -> List[int]:
    result = [0] * len(temperatures)
    stack: List[int] = []  # indices with decreasing temperatures

    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev_day = stack.pop()
            result[prev_day] = i - prev_day
        stack.append(i)
    return result


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1, 1, 4, 2, 1, 1, 0, 0
    ]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    print("Daily temperatures passed.")
