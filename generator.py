# generator.py

import random
from graph import Graph


class GraphGenerator:

    @staticmethod
    def sparse_graph(n, weight_range=(1, 20), seed=None):


        if seed is not None:
            random.seed(seed)

        graph = Graph(n)

        max_edges = n * (n - 1)
        m = min(n, max_edges)

        edges = set()

        while len(edges) < m:

            u = random.randrange(n)
            v = random.randrange(n)

            if u == v:
                continue

            if (u, v) in edges:
                continue

            w = random.randint(*weight_range)

            graph.add_edge(u, v, w)

            edges.add((u, v))

        return graph

    @staticmethod
    def dense_graph(n, density=0.75, weight_range=(1, 20), seed=None):

        if seed is not None:
            random.seed(seed)

        graph = Graph(n)

        for u in range(n):

            for v in range(n):

                if u == v:
                    continue

                if random.random() <= density:

                    graph.add_edge(
                        u,
                        v,
                        random.randint(*weight_range)
                    )

        return graph

    @staticmethod
    def complete_graph(n, weight_range=(1, 20), seed=None):

        if seed is not None:
            random.seed(seed)

        graph = Graph(n)

        for u in range(n):

            for v in range(n):

                if u == v:
                    continue

                graph.add_edge(
                    u,
                    v,
                    random.randint(*weight_range)
                )

        return graph

    @staticmethod
    def random_graph(n,
                     density=0.4,
                     weight_range=(1, 20),
                     seed=None):
        """
        Grafo aleatorio.
        """

        if seed is not None:
            random.seed(seed)

        graph = Graph(n)

        for u in range(n):

            for v in range(n):

                if u == v:
                    continue

                if random.random() < density:

                    graph.add_edge(
                        u,
                        v,
                        random.randint(*weight_range)
                    )

        return graph

    @staticmethod
    def positive_weight_graph(n,
                              density=0.5,
                              min_weight=1,
                              max_weight=100,
                              seed=None):


        return GraphGenerator.random_graph(
            n=n,
            density=density,
            weight_range=(min_weight, max_weight),
            seed=seed
        )

    @staticmethod
    def mixed_weight_graph(n,
                           density=0.5,
                           min_weight=-10,
                           max_weight=20,
                           seed=None):

        if seed is not None:
            random.seed(seed)

        graph = Graph(n)

        for u in range(n):

            for v in range(n):

                if u == v:
                    continue

                if random.random() < density:

                    graph.add_edge(
                        u,
                        v,
                        random.randint(min_weight, max_weight)
                    )

        return graph

    @staticmethod
    def connected_random_graph(n,
                               density=0.3,
                               weight_range=(1, 20),
                               seed=None):


        if seed is not None:
            random.seed(seed)

        graph = Graph(n)

        edges = set()

        # Cadena principal

        for i in range(n - 1):

            w = random.randint(*weight_range)

            graph.add_edge(i, i + 1, w)

            edges.add((i, i + 1))

        # Agregar aristas aleatorias

        for u in range(n):

            for v in range(n):

                if u == v:
                    continue

                if (u, v) in edges:
                    continue

                if random.random() < density:

                    graph.add_edge(
                        u,
                        v,
                        random.randint(*weight_range)
                    )

        return graph