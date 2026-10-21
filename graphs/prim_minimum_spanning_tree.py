"""Prim's Minimum Spanning Tree Algorithm.

Grow a minimum spanning tree from an arbitrary start node using a min-heap.

Time Complexity: O((V + E) log V)
Space Complexity: O(V + E)
"""

import heapq
from typing import Dict, List, Tuple


def prim_mst(n: int, adj: Dict[int, List[Tuple[int, int]]]) -> int:
    visited = set()
    heap: List[Tuple[int, int]] = [(0, 0)]
    total_weight = 0

    while heap and len(visited) < n:
        w, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        total_weight += w
        for v, edge_w in adj[u]:
            if v not in visited:
                heapq.heappush(heap, (edge_w, v))

    return total_weight if len(visited) == n else -1


if __name__ == "__main__":
    graph = {
        0: [(1, 2), (3, 6)],
        1: [(0, 2), (2, 3), (3, 8), (4, 5)],
        2: [(1, 3), (4, 7)],
        3: [(0, 6), (1, 8)],
        4: [(1, 5), (2, 7)],
    }
    assert prim_mst(5, graph) == 16
    print("Prim MST total weight:", prim_mst(5, graph))
