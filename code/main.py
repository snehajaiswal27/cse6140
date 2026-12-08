# Command-line entry point for running TSP algorithms and writing required solution files.

import argparse
import os
import sys
import time

from parser import parse_data
from distance_matrix import distance_matrix
from brute_force import brute_force
from approx import approximation
from local_search import local_search


def normalize_method(method):
    method = method.lower()
    aliases = {
        "bf": "BF",
        "bruteforce": "BF",
        "brute_force": "BF",
        "approx": "Approx",
        "approximation": "Approx",
        "ls": "LS",
        "localsearch": "LS",
        "local_search": "LS",
    }
    if method not in aliases:
        raise ValueError("method must be BF, Approx, or LS")
    return aliases[method]


def output_filename(instance_name, method, cutoff=None, seed=None):
    parts = [instance_name, method]
    if method == "BF" and cutoff is not None:
        parts.append(format(cutoff, "g"))
    elif method == "LS":
        if cutoff is not None:
            parts.append(format(cutoff, "g"))
        if seed is not None:
            parts.append(str(seed))
    return "_".join(parts) + ".sol"


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Run a TSP algorithm")
    parser.add_argument("-inst", "--instance", required=True)
    parser.add_argument("-alg", "--method", required=True)
    parser.add_argument("-time", "--cutoff", type=float, default=None)
    parser.add_argument("-seed", "--seed", type=int, default=None)
    return parser, parser.parse_args(argv)


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]

    argument_parser, args = parse_args(argv)
    try:
        method = normalize_method(args.method)
        ids, coordinates = parse_data(args.instance)
        distances = distance_matrix(coordinates)
    except (OSError, ValueError) as error:
        argument_parser.error(str(error))

    instance_name = os.path.splitext(os.path.basename(args.instance))[0].lower()
    seed = None
    if method in ("BF", "LS") and (args.cutoff is None or not args.cutoff > 0):
        argument_parser.error(f"{method} requires a cutoff time greater than 0")

    start_time = time.perf_counter()
    if method == "BF":
        cost, tour_indices, search_completed = brute_force(distances, args.cutoff)
    elif method == "Approx":
        tour_indices, cost = approximation(distances)
    else:
        seed = args.seed if args.seed is not None else 0
        tour_indices, cost = local_search(distances, args.cutoff, seed)
    elapsed = time.perf_counter() - start_time

    tour_ids = [ids[index] for index in tour_indices]
    if not tour_ids:
        return 1

    filename = output_filename(instance_name, method, args.cutoff, seed)
    with open(filename, "w", encoding="utf-8") as output:
        output.write(f"{float(cost)}\n")
        output.write(",".join(str(vertex_id) for vertex_id in tour_ids) + "\n")

    if method == "BF":
        full_tour = (len(tour_indices) == len(ids) and set(tour_indices) == set(range(len(ids))))
        print(f"{instance_name} {method} {elapsed:.6f} {cost} full_tour={full_tour} search_completed={search_completed}")
    else:
        print(f"{instance_name} {method} {elapsed:.6f} {cost}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())