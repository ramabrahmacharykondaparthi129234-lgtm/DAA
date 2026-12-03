import heapq

def prim(graph):
    n = len(graph)
    visited = [False] * n
    pq = [(0, 0)]
    total_cost = 0

    while pq:
        w, v = heapq.heappop(pq)

        if visited[v]:
            continue

        visited[v] = True
        total_cost += w

        for neigh, weight in graph[v]:
            if not visited[neigh]:
                heapq.heappush(pq, (weight, neigh))

    return total_cost


graph = {
    0: [(1, 2), (2, 3)],
    1: [(0, 2), (2, 1), (3, 4)],
    2: [(0, 3), (1, 1), (3, 5)],
    3: [(1, 4), (2, 5)]
}

print("Minimum cost:", prim(graph))
