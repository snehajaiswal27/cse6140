# Implements local search for the project problem using 2-opt hill climbing

import random
import time

def generate_initial_tour(distances, rng):
    n = len(distances)
    tour = []
    # add each city 
    for x in range(n):
        tour.append(x)
    # randomize order
    rng.shuffle(tour)
    return tour

def tour_cost(tour, distances):
    tot = 0
    n = len(tour)
    # iterate through each city
    for x in range(n):
        curr = tour[x]
        # find next city and circle back to first city
        next = tour[(x + 1) % n]
        tot += distances[curr][next]
    return tot

def two_opt_swap(tour, i, j):
    # split tour into 3 sections
    first = tour[:i]
    mid = tour[i:j+1]
    last = tour[j+1:]
    mid.reverse()
    new = first + mid + last
    return new

def two_opt(tour, distances, deadline):
    best_tour = tour.copy()
    best_cost = tour_cost(best_tour, distances)
    n = len(best_tour)
    improved = True
    while improved:
        improved = False
        for i in range(1, n - 1):
            if time.perf_counter() >= deadline:
                return best_tour, best_cost
            for j in range(i + 1, n):
                # find 4 cities involved
                a = best_tour[i - 1]
                b = best_tour[i]
                c = best_tour[j]
                d = best_tour[(j + 1) % n]

                # delta formula from slides
                old = distances[a][b] + distances[c][d]
                new = distances[a][c] + distances[b][d]
                cost_diff = new - old

                # apply 2-opt move if it decreases tot cost
                if cost_diff < 0:
                    best_tour[i:j+1] = best_tour[i:j+1][::-1]
                    best_cost = best_cost + cost_diff
                    improved = True
    return best_tour, best_cost

def local_search(distances, cutoff, seed):
    rng = random.Random(seed)
    # find when algo should stop
    start_time = time.perf_counter()
    deadline = start_time + cutoff

    init = generate_initial_tour(distances, rng)
    best_tour, best_cost = two_opt(init, distances, deadline)
    restarts = 1
    restarts_without_improvement = 0
    # continue improving tours until no more time left
    while (time.perf_counter() < deadline and restarts < 200
           and restarts_without_improvement < 50):
        init = generate_initial_tour(distances, rng)

        # improve tour with 2-opt
        new_tour, new_cost = two_opt(init, distances, deadline)
        restarts += 1
        # update best solution if applicable
        if new_cost < best_cost:
            best_tour = new_tour.copy()
            best_cost = new_cost
            restarts_without_improvement = 0
        else:
            restarts_without_improvement += 1
    return best_tour, best_cost
