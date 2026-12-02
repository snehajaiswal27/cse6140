# Implements the 2-approximation algorithm for the TSP using Prim's MST and preorder DFS.

def prim_mst(distances, start=0):
    """Build a minimum spanning tree and return the MST adjacency list."""
    n = len(distances)
    if n == 0:
        return []

    in_mst = [False] * n
    key = [float("inf")] * n
    parent = [-1] * n
    key[start] = 0

    for _ in range(n):
        u = -1
        for v in range(n):
            if not in_mst[v] and (u == -1 or key[v] < key[u]):
                u = v

        in_mst[u] = True
        for v in range(n):
            if not in_mst[v] and distances[u][v] < key[v]:
                key[v] = distances[u][v]
                parent[v] = u

    mst = [[] for _ in range(n)]
    for v in range(n):
        if parent[v] != -1:
            u = parent[v]
            mst[u].append(v)
            mst[v].append(u)
    return mst


def preorder_dfs(mst, start=0):
    """Perform a preorder walk of the MST."""
    visited = [False] * len(mst)
    tour = []

    def visit(vertex):
        visited[vertex] = True
        tour.append(vertex)
        for neighbor in mst[vertex]:
            if not visited[neighbor]:
                visit(neighbor)

    visit(start)
    return tour


def tour_cost(tour, distances):
    if not tour:
        return 0
    return sum(
        distances[tour[i]][tour[(i + 1) % len(tour)]]
        for i in range(len(tour))
    )


def approximation(distances):
    """Return a full tour and its cost using the MST 2-approximation."""
    if not distances:
        return [], 0

    mst = prim_mst(distances)
    tour = preorder_dfs(mst)
    return tour, tour_cost(tour, distances)