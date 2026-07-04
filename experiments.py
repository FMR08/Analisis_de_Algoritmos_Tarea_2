# experiments.py

import csv
import statistics
import time

from bellman_ford import all_pairs_bellman_ford
from floyd import floyd_warshall
from generator import GraphGenerator


REPETITIONS = 32


def measure_time(algorithm, graph, repetitions=REPETITIONS):

    times = []

    for _ in range(repetitions):

        start = time.perf_counter()

        algorithm(graph)

        end = time.perf_counter()

        times.append(end - start)

    mean = statistics.mean(times)

    if len(times) > 1:
        std = statistics.stdev(times)
    else:
        std = 0.0

    return mean, std


def save_csv(filename, results):

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "n",
            "bellman_mean",
            "bellman_std",
            "floyd_mean",
            "floyd_std"
        ])

        writer.writerows(results)


def run_experiment(name, generator, sizes):

    results = []

    for n in sizes:

        graph = generator(n)

        bf_mean, bf_std = measure_time(
            all_pairs_bellman_ford,
            graph
        )

        fw_mean, fw_std = measure_time(
            floyd_warshall,
            graph
        )

        results.append([
            n,
            bf_mean,
            bf_std,
            fw_mean,
            fw_std
        ])

    return results


def experiment_sparse():

    sizes = [20,40,60,80,100,120]

    results = run_experiment(
        "GRAFOS DISPERSOS",
        GraphGenerator.sparse_graph,
        sizes
    )

    save_csv("results_sparse.csv", results)


def experiment_dense():

    sizes = [20,40,60,80,100,120]

    results = run_experiment(
        "GRAFOS DENSOS",
        GraphGenerator.dense_graph,
        sizes
    )

    save_csv("results_dense.csv", results)


def experiment_complete():

    sizes = [20,40,60,80,100,120]

    results = run_experiment(
        "GRAFOS COMPLETOS",
        GraphGenerator.complete_graph,
        sizes
    )

    save_csv("results_complete.csv", results)


def experiment_random():

    sizes = [20,40,60,80,100,120]

    results = run_experiment(
        "GRAFOS ALEATORIOS",
        GraphGenerator.random_graph,
        sizes
    )

    save_csv("results_random.csv", results)


def main():

    print("Bellman-Ford y Floyd-Warshall:")

    experiment_sparse()

    experiment_dense()

    experiment_complete()

    experiment_random()

    print("\nExperimentos finalizados.")

    print("\nresultados guardados")


if __name__ == "__main__":
    main()