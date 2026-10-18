"""Bellman-Ford Shortest Path Algorithm.

Compute single-source shortest paths supporting negative edge weights and
detect reachable negative-weight cycles.

Time Complexity: O(V * E)
Space Complexity: O(V)
"""

from typing import List, Optional, Tuple


def bellman_ford(
    num_vertices: int, edges: List[Tuple[int, int, int]], source: int
) -> Optional[List[float]]:
    dist: List[float] = [float("inf")] * num_vertices
    dist[source] = 0

    for _ in range(num_vertices - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            break

    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None  # Negative cycle detected

    return dist


if __name__ == "__main__":
    edges = [(0, 1, -1), (0, 2, 4), (1, 2, 3), (1, 3, 2), (1, 4, 2), (3, 2, 5), (3, 1, 1), (4, 3, -3)]
    assert bellman_ford(5, edges, 0) == [0, -1, 2, -2, 1]
    neg_cycle = [(0, 1, 1), (1, 2, -3), (2, 0, 1)]
    assert bellman_ford(3, neg_cycle, 0) is None
    print("Bellman-Ford passed.")
