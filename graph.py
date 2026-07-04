
INF = float("inf")


class Graph:

    def __init__(self, n):
        self.n = n
        self.edges = []

        self.matrix = [[INF for _ in range(n)] for _ in range(n)]

        for i in range(n):
            self.matrix[i][i] = 0

    def add_edge(self, u, v, w):
        self.edges.append((u, v, w))
        self.matrix[u][v] = w

    def print_matrix(self):
        for row in self.matrix:
            print(row)

    def print_edges(self):
        
        for edge in self.edges:
            print(edge)
    