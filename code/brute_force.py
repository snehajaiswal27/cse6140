import time 

def brute_force(matrix, cutoff):

    if not matrix:
        return 0, [], True

    best_path = list(range(len(matrix)))

    best = sum(matrix[i][(i + 1) % len(matrix)] for i in best_path)
    path = [0] 
    start = time.monotonic()

    def search(path, cost, best, best_path):
        if time.monotonic() - start >= cutoff:
            return best, best_path, False

        if len(path) == len(matrix):
            if cost + matrix[path[-1]][0] < best:
                return cost + matrix[path[-1]][0], path, True
            return best, best_path, True

        for i in range(1, len(matrix)):
            # prev no prude 
            # only if i not in path 
            if i not in path and cost + matrix[path[-1]][i] < best:
                best, best_path, complete = search(
                    path + [i], cost + matrix[path[-1]][i], best, best_path
                )
                if not complete:
                    return best, best_path, False

        return best, best_path, True

    return search([0], 0, best, best_path)

    """
    if len(path) == len(matrix):
        total = sum(matrix[path[i]][path[(i + 1) % len(path)]] for i in range(len(path)))

    if total < best:
        return total, path, True
    return best, best_path, True
    """