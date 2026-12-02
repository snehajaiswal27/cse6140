# Command-line entry point for running TSP algorithms and writing required solution files.

import argparse
import os
import sys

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
        parts.append(str(cutoff))
    elif method == "LS":
        if cutoff is not None:
            parts.append(str(cutoff))
        if seed is not None:
            parts.append(str(seed))
    return " ".join(parts) + ".sol"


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

    if method == "BF":
        cutoff = args.cutoff
        if cutoff is None:
            argument_parser.error("BF requires a cutoff time")
        tour_indices, cost, full_tour = brute_force(distances, cutoff)
        _ = full_tour
    elif method == "Approx":
        tour_indices, cost = approximation(distances)
    else:
        if args.cutoff is None:
            argument_parser.error("LS requires a cutoff time")
        seed = args.seed if args.seed is not None else 0
        tour_indices, cost = local_search(distances, args.cutoff, seed)

    tour_ids = [ids[index] for index in tour_indices]
    if not tour_ids:
        return 1

    instance_name = os.path.splitext(os.path.basename(args.instance))[0].lower()
    seed = args.seed if method == "LS" and args.seed is not None else None
    filename = output_filename(instance_name, method, args.cutoff, seed)
    with open(filename, "w", encoding="utf-8") as output:
        output.write(f"{float(cost)}\n")
        output.write(",".join(str(vertex_id) for vertex_id in tour_ids) + "\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())