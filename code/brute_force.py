"""
This is brute-force TSP with DFS byusing branch and bound pruning.
This explores tours that are possible by starting at vertex 0 and 
returning the cheapest one tour that is complete and that is found 
before the cutoff time. If the search ends then it is optimal
"""

import time 

def brute_force(matrix, cutoff):

    if not matrix:
        return 0, [], True

    # Initialize the best solution with a tour that is valid 
    # This way a complete tour will always be able to be returned 
    # And this happens even if the time limit is hit 

    best_path = list(range(len(matrix)))

    best = sum(matrix[i][(i + 1) % len(matrix)] for i in best_path)
    path = [0] 
    start = time.monotonic()

    def search(path, cost, best, best_path):
        # Stop the search when you hit the cutoff time
        # False means that the search didnt complete

        if time.monotonic() - start >= cutoff:
            return best, best_path, False

        # When you visit all the verticies then add the edge back to 0
        # and update the best tour if needed
        if len(path) == len(matrix):
            if cost + matrix[path[-1]][0] < best:
                return cost + matrix[path[-1]][0], path, True
            return best, best_path, True

        # Try each of the verticies that have not been visited and keep 
        # the vertex 0 fixes as start
        for i in range(1, len(matrix)):
            # prune the paths whose current cost is alr at least the best known tour cost
            if i not in path and cost + matrix[path[-1]][i] < best:
                best, best_path, complete = search(
                    path + [i], cost + matrix[path[-1]][i], best, best_path
                )
                # propogate cutoff signal 
                if not complete:
                    return best, best_path, False
 
        return best, best_path, True

    return search([0], 0, best, best_path)