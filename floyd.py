from copy import deepcopy
from graph import INF


def floyd_warshall(graph):

    dist = deepcopy(graph.matrix)

    n = graph.n

    for k in range(n):

        for i in range(n):

            if dist[i][k] == INF:
                continue

            for j in range(n):

                if dist[k][j] == INF:
                    continue

                new_distance = dist[i][k] + dist[k][j]

                if new_distance < dist[i][j]:
                    dist[i][j] = new_distance

    return dist