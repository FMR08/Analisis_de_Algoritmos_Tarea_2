# main.py

from graph import Graph
from bellman_ford import all_pairs_bellman_ford
from floyd import floyd_warshall


def print_matrix(matrix):
    for row in matrix:
        formatted = []

        for value in row:
            if value == float("inf"):
                formatted.append("INF")
            else:
                formatted.append(str(value))

        print("\t".join(formatted))


def main():

    print(" Bellman-Ford y Floyd-Warshall")

    graph = Graph(4)

    graph.add_edge(0, 1, 4)
    graph.add_edge(0, 2, 10)
    graph.add_edge(1, 2, 3)
    graph.add_edge(1, 3, 7)
    graph.add_edge(2, 3, 1)

    print("Lista de aristas:")
    graph.print_edges()

    print("\nMatriz de adyacencia:")
    graph.print_matrix()

    print("\nEjecutando Bellman-Ford..")

    bellman = all_pairs_bellman_ford(graph)

    print("\nMatriz de distancias:")
    print_matrix(bellman)

    print("\nEjecutando Floyd-Warshall...")

    floyd = floyd_warshall(graph)

    print("\nMatriz de distancias:")
    print_matrix(floyd)

    if bellman == floyd:
        print("\nAmbos algoritmos producen exactamente la misma matriz de distancias.")
    else:
        print("\nLos algoritmos producen resultados distintos.")

        print("\nBellman-Ford:")
        print_matrix(bellman)

        print("\nFloyd-Warshall:")
        print_matrix(floyd)


if __name__ == "__main__":
    main()