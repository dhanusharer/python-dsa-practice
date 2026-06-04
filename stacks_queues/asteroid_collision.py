"""Asteroid Collision.

Simulate asteroids moving along a line; positive moves right, negative moves left.
When two meet, the smaller explodes; equal sizes both explode.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def asteroid_collision(asteroids: List[int]) -> List[int]:
    stack: List[int] = []
    for ast in asteroids:
        alive = True
        while alive and ast < 0 and stack and stack[-1] > 0:
            if stack[-1] < -ast:
                stack.pop()
            elif stack[-1] == -ast:
                stack.pop()
                alive = False
            else:
                alive = False
        if alive:
            stack.append(ast)
    return stack


if __name__ == "__main__":
    assert asteroid_collision([5, 10, -5]) == [5, 10]
    assert asteroid_collision([8, -8]) == []
    assert asteroid_collision([10, 2, -5]) == [10]
    assert asteroid_collision([-2, -1, 1, 2]) == [-2, -1, 1, 2]
    print("Asteroid collision passed.")
