from graph import Graph, INF
from bellman_ford import all_pairs_bellman_ford
from floyd import floyd_warshall


def compare_algorithms(graph, expected=None):

    bf = all_pairs_bellman_ford(graph)
    fw = floyd_warshall(graph)

    assert bf == fw, "Bellman-Ford y Floyd-Warshall entregan resultados distintos."

    if expected is not None:
        assert bf == expected, "Bellman-Ford no coincide con el resultado esperado."
        assert fw == expected, "Floyd-Warshall no coincide con el resultado esperado."


def test_basic_graph():
    graph = Graph(4)

    graph.add_edge(0, 1, 4)
    graph.add_edge(0, 2, 10)
    graph.add_edge(1, 2, 3)
    graph.add_edge(2, 3, 1)
    graph.add_edge(1, 3, 7)

    expected = [
        [0, 4, 7, 8],
        [INF, 0, 3, 4],
        [INF, INF, 0, 1],
        [INF, INF, INF, 0],
    ]

    compare_algorithms(graph, expected)


def test_single_node():
    graph = Graph(1)

    expected = [
        [0]
    ]

    compare_algorithms(graph, expected)


def test_disconnected_graph():
    graph = Graph(4)

    graph.add_edge(0, 1, 5)

    expected = [
        [0, 5, INF, INF],
        [INF, 0, INF, INF],
        [INF, INF, 0, INF],
        [INF, INF, INF, 0],
    ]

    compare_algorithms(graph, expected)


def test_negative_edges():
    graph = Graph(4)

    graph.add_edge(0, 1, 1)
    graph.add_edge(1, 2, -2)
    graph.add_edge(2, 3, 1)
    graph.add_edge(0, 3, 10)

    expected = [
        [0, 1, -1, 0],
        [INF, 0, -2, -1],
        [INF, INF, 0, 1],
        [INF, INF, INF, 0],
    ]

    compare_algorithms(graph, expected)


def test_negative_cycle():

    graph = Graph(3)

    graph.add_edge(0, 1, 1)
    graph.add_edge(1, 2, -3)
    graph.add_edge(2, 0, 1)

    raised = False
    try:
        all_pairs_bellman_ford(graph)
    except ValueError:
        raised = True

    assert raised, "Bellman-Ford no detectó el ciclo negativo."

    fw = floyd_warshall(graph)
    assert fw[0][0] < 0, "Floyd-Warshall no refleja el ciclo negativo en la diagonal."


def test_multiple_paths():
    graph = Graph(4)

    graph.add_edge(0, 1, 5)
    graph.add_edge(0, 2, 2)
    graph.add_edge(2, 1, 1)
    graph.add_edge(1, 3, 2)
    graph.add_edge(2, 3, 10)

    expected = [
        [0, 3, 2, 5],
        [INF, 0, INF, 2],
        [INF, 1, 0, 3],
        [INF, INF, INF, 0],
    ]

    compare_algorithms(graph, expected)


def test_complete_graph():
    graph = Graph(3)

    graph.add_edge(0, 1, 2)
    graph.add_edge(0, 2, 5)
    graph.add_edge(1, 0, 2)
    graph.add_edge(1, 2, 1)
    graph.add_edge(2, 0, 5)
    graph.add_edge(2, 1, 1)

    expected = [
        [0, 2, 3],
        [2, 0, 1],
        [3, 1, 0],
    ]

    compare_algorithms(graph, expected)


if __name__ == "__main__":

    test_single_node()
    test_basic_graph()
    test_disconnected_graph()
    test_negative_edges()
    test_negative_cycle()
    test_multiple_paths()
    test_complete_graph()

    print("\nTodas las pruebas fueron completadas")