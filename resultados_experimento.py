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
    # Floyd-Warshall es O(n^3) sin importar la densidad del grafo.
    c = last_time / (ns[-1] ** 3)
    return [c * (x ** 3) for x in ns]


def theoretical_bf(ns, last_time, power):
    # Algoritmo Base: O(n^2 * m). power=3 si m=O(n) (disperso),
    # power=4 si m=O(n^2) (denso, completo, aleatorio).
    c = last_time / (ns[-1] ** power)
    return [c * (x ** power) for x in ns]


def make_graph(csv_file,
               title,
               output_image,
               bf_power):
    """
    bf_power: exponente teórico del Algoritmo Base para este tipo de
    grafo, según su densidad de aristas m:
      - bf_power=3 cuando m=O(n)   (grafo disperso)
      - bf_power=4 cuando m=O(n^2) (grafo denso, completo o aleatorio)
    """

    (n, bf, bf_std, fw, fw_std) = load_results(csv_file)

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

    bf_theory = theoretical_bf(n, bf[-1], bf_power)
    fw_theory = theoretical_fw(n, fw[-1])

    plt.plot(
        n,
        bf_theory,
        "--",
        label=f"Bellman (teórico, O(n^{bf_power}))"
    )

    plt.plot(
        n,
        fw_theory,
        "--",
        label="Floyd (teórico, O(n^3))"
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

    # sparse_graph: m = O(n) -> Algoritmo Base es O(n^3)
    make_graph(
        "results_sparse.csv",
        "Grafos dispersos",
        "graph_sparse.png",
        bf_power=3
    )

    # dense_graph (densidad 0.75): m = O(n^2) -> Algoritmo Base es O(n^4)
    make_graph(
        "results_dense.csv",
        "Grafos densos",
        "graph_dense.png",
        bf_power=4
    )

    # complete_graph: m = O(n^2) -> Algoritmo Base es O(n^4)
    make_graph(
        "results_complete.csv",
        "Grafos completos",
        "graph_complete.png",
        bf_power=4
    )

    # random_graph (densidad 0.4): m = O(n^2) -> Algoritmo Base es O(n^4)
    # (antes se usaba dense=False para este caso, dibujando por error
    # una curva teórica O(n^3) que no corresponde a la densidad real)
    make_graph(
        "results_random.csv",
        "Grafos aleatorios",
        "graph_random.png",
        bf_power=4
    )

    print()

    print("experimentos completado")


if __name__ == "__main__":

    main()