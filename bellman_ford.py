from graph import INF


def bellman_ford(graph, source):
    dist = [INF] * graph.n
    dist[source] = 0

    for _ in range(graph.n - 1):

        updated = False

        for u, v, w in graph.edges:

            if dist[u] != INF and dist[u] + w < dist[v]:

                dist[v] = dist[u] + w
                updated = True

        if not updated:
            break

    for u, v, w in graph.edges:

        if dist[u] != INF and dist[u] + w < dist[v]:
            raise ValueError("El grafo contiene un ciclo negativo.")

    return dist


def all_pairs_bellman_ford(graph):

    distances = []

    for source in range(graph.n):
        distances.append(bellman_ford(graph, source))

    return distances