"""Course Schedule (Topological Sort via Kahn's Algorithm).

Determine a valid course order given prerequisite edges, or return [] if cyclic.

Time Complexity: O(V + E)
Space Complexity: O(V + E)
"""

from collections import deque
from typing import List


def find_course_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    adj: List[List[int]] = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses

    for course, prereq in prerequisites:
        adj[prereq].append(course)
        indegree[course] += 1

    queue = deque(i for i in range(num_courses) if indegree[i] == 0)
    order: List[int] = []

    while queue:
        curr = queue.popleft()
        order.append(curr)
        for nxt in adj[curr]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    return order if len(order) == num_courses else []


if __name__ == "__main__":
    order = find_course_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
    assert len(order) == 4 and order[0] == 0 and order[-1] == 3
    assert find_course_order(2, [[1, 0], [0, 1]]) == []
    print("Course schedule topo sort passed:", order)
