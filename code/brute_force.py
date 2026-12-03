# Finds the shortest TSP tour by brute force until the cutoff time.

import time 

def brute_force(matrix, cutoff):

    if not matrix:
        return [], 0, True

    best_path = list(range(len(matrix)))

    best = sum(matrix[i][(i + 1) % len(matrix)] for i in best_path)
    start = time.monotonic()

    def search(path, visited, cost, best, best_path):
        if time.monotonic() - start >= cutoff:
            return best_path, best, False

        if len(path) == len(matrix):
            total = cost + matrix[path[-1]][0]
            if total < best:
                return path[:], total, True
            return best_path, best, True

        for i in range(1, len(matrix)):
            next_cost = cost + matrix[path[-1]][i]
            if not visited[i] and next_cost < best:
                visited[i] = True
                path.append(i)
                best_path, best, complete = search(
                    path, visited, next_cost, best, best_path
                )
                path.pop()
                visited[i] = False
                if not complete:
                    return best_path, best, False

        return best_path, best, True

    visited = [False] * len(matrix)
    visited[0] = True
    return search([0], visited, 0, best, best_path)