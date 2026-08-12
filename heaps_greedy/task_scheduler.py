"""Task Scheduler.

Calculate the minimum intervals needed to finish all CPU tasks with cooldown n.

Time Complexity: O(T)
Space Complexity: O(1)
"""

from collections import Counter
from typing import List


def least_interval(tasks: List[str], n: int) -> int:
    counts = Counter(tasks).values()
    max_freq = max(counts)
    max_count = sum(1 for c in counts if c == max_freq)
    frame_slots = (max_freq - 1) * (n + 1) + max_count
    return max(len(tasks), frame_slots)


if __name__ == "__main__":
    assert least_interval(["A", "A", "A", "B", "B", "B"], 2) == 8
    assert least_interval(["A", "A", "A", "B", "B", "B"], 0) == 6
    assert least_interval(["A", "C", "A", "B", "D", "B"], 1) == 6
    print("Task scheduler passed.")
