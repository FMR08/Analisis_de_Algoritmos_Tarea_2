import csv
import time

from graph import Graph, INF
from floyd import floyd_warshall


def read_mtx(filename, undirected=True):
    with open(filename, "r") as file:
        lines = file.readlines()

    graph = None
    n = None

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if line.startswith("%"):
            continue

        parts = line.split()

        if n is None:
            rows = int(parts[0])
            cols = int(parts[1])
            n = max(rows, cols)
            graph = Graph(n)
            continue

        u = int(parts[0]) - 1
        v = int(parts[1]) - 1

        if len(parts) == 2:
            w = 1
        else:
            w = float(parts[2])

        graph.add_edge(u, v, w)

        if undirected and u != v:
            graph.add_edge(v, u, w)

    return graph


def read_edges(filename, undirected=True):
    """
    Lee un grafo en formato de lista de aristas (.edges).

    undirected=True (por defecto): agrega también la arista inversa (v, u).
    bio-SC-TS es una red biológica no dirigida; sin espejar, la lectura
    resulta en un grafo dirigido incompleto que no representa la red real.
    """
    edges = []
    max_node = -1

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith("%"):
                continue

            if line.startswith("#"):
                continue

            parts = line.split()

            if len(parts) < 2:
                continue

            u = int(parts[0])
            v = int(parts[1])

            if len(parts) >= 3:
                w = float(parts[2])
            else:
                w = 1

            edges.append((u, v, w))
            max_node = max(max_node, u, v)

    graph = Graph(max_node + 1)

    for u, v, w in edges:
        graph.add_edge(u, v, w)

        if undirected and u != v:
            graph.add_edge(v, u, w)

    return graph


def export_csv(distances, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["origen", "destino", "distancia"])

        n = len(distances)

        for i in range(n):
            for j in range(n):
                d = distances[i][j]

                if d == INF:
                    value = "INF"
                else:
                    value = d

                writer.writerow([i, j, value])


def process_dataset(input_file, output_csv):
    if input_file.endswith(".mtx"):
        graph = read_mtx(input_file)
    elif input_file.endswith(".edges"):
        graph = read_edges(input_file)
    else:
        raise ValueError("Formato no soportado.")

    print(f"Nodos : {graph.n}")
    print(f"Aristas: {len(graph.edges)}")

    start = time.perf_counter()

    distances = floyd_warshall(graph)

    end = time.perf_counter()

    print(f"Tiempo: {end-start:.6f} segundos")

    export_csv(distances, output_csv)

    print(f"CSV generado: {output_csv}")


def main():
    datasets = [
        ("power-685-bus.mtx", "power-685-bus.csv"),
        ("bio-SC-TS.edges", "bio-SC-TS.csv"),
    ]

    for input_file, output_file in datasets:
        try:
            process_dataset(input_file, output_file)
        except FileNotFoundError:
            print(f"No se encontró {input_file}")
        except Exception as e:
            print(f"Error procesando {input_file}")
            print(e)


if __name__ == "__main__":
    main()