import csv
import math

import matplotlib.pyplot as plt


# ==========================================================
# Lectura CSV
# ==========================================================

def load_results(filename):

    n = []

    bellman_mean = []
    bellman_std = []

    floyd_mean = []
    floyd_std = []

    with open(filename, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            n.append(int(row["n"]))

            bellman_mean.append(
                float(row["bellman_mean"])
            )

            bellman_std.append(
                float(row["bellman_std"])
            )

            floyd_mean.append(
                float(row["floyd_mean"])
            )

            floyd_std.append(
                float(row["floyd_std"])
            )

    return (
        n,
        bellman_mean,
        bellman_std,
        floyd_mean,
        floyd_std
    )

def theoretical_fw(ns, last_time):

    c = last_time / (ns[-1] ** 3)

    return [

        c * (x ** 3)

        for x in ns

    ]


def theoretical_bf_sparse(ns, last_time):

    c = last_time / (ns[-1] ** 3)

    return [

        c * (x ** 3)

        for x in ns

    ]


def theoretical_bf_dense(ns, last_time):

    c = last_time / (ns[-1] ** 4)

    return [

        c * (x ** 4)

        for x in ns

    ]

def make_graph(csv_file,
               title,
               output_image,
               dense=False):

    (n,bf,bf_std,fw,fw_std) = load_results(csv_file)

    plt.figure(figsize=(9, 6))

    plt.errorbar(
        n,
        bf,
        yerr=bf_std,
        marker="o",
        capsize=4,
        label="Bellman-Ford"
    )

    plt.errorbar(
        n,
        fw,
        yerr=fw_std,
        marker="s",
        capsize=4,
        label="Floyd-Warshall"
    )

    if dense:

        bf_theory = theoretical_bf_dense(
            n,
            bf[-1]
        )

    else:

        bf_theory = theoretical_bf_sparse(
            n,
            bf[-1]
        )

    fw_theory = theoretical_fw(
        n,
        fw[-1]
    )

    plt.plot(
        n,
        bf_theory,
        "--",
        label="Bellman (teórico)"
    )

    plt.plot(
        n,
        fw_theory,
        "--",
        label="Floyd (teórico)"
    )

    plt.title(title)

    plt.xlabel("Número de nodos")

    plt.ylabel("Tiempo (segundos)")

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        output_image,
        dpi=300
    )

    plt.close()

    print(f"Generado {output_image}")

def main():

    make_graph(
        "results_sparse.csv",
        "Grafos dispersos",
        "graph_sparse.png",
        dense=False
    )

    make_graph(
        "results_dense.csv",
        "Grafos densos",
        "graph_dense.png",
        dense=True
    )

    make_graph(
        "results_complete.csv",
        "Grafos completos",
        "graph_complete.png",
        dense=True
    )

    make_graph(
        "results_random.csv",
        "Grafos aleatorios",
        "graph_random.png",
        dense=False
    )

    print()

    print("experimentos completado")


if __name__ == "__main__":

    main()