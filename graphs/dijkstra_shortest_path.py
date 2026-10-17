"""Dijkstra's Shortest Path Algorithm.

Compute single-source shortest path distances in a weighted graph with
non-negative edge weights using a binary min-heap.

Time Complexity: O((V + E) log V)
Space Complexity: O(V + E)
"""

import heapq
from typing import Dict, List, Tuple


def dijkstra(graph: Dict[str, List[Tuple[str, int]]], start: str) -> Dict[str, float]:
    dist: Dict[str, float] = {node: float("inf") for node in graph}
    dist[start] = 0
    heap: List[Tuple[int, str]] = [(0, start)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, weight in graph[u]:
            nd = d + weight
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist


if __name__ == "__main__":
    g = {
        "A": [("B", 4), ("C", 1)],
        "B": [("E", 4)],
        "C": [("B", 2), ("D", 4)],
        "D": [("E", 4)],
        "E": [],
    }
    assert dijkstra(g, "A") == {"A": 0, "B": 3, "C": 1, "D": 5, "E": 7}
    print("Dijkstra distances:", dijkstra(g, "A"))
