NIL = None
WHITE = "WHITE"
GRAY = "GRAY"
BLACK = "BLACK"
INF = float("inf")

time = 0


# =====================================================================
# СТРУКТУРИ ДАНИХ ГРАФА
# =====================================================================

class Vertex:
    def __init__(self, key):
        self.key = key          # номер вершини (0..7)
        self.color = WHITE      # колір вершини (u.color)
        self.d = INF            # час відкриття вершини (u.d)
        self.f = INF            # час завершення обробки вершини (u.f)
        self.pi = NIL           # попередник у лісі пошуку вглиб (u.π)

    def __str__(self):
        return str(self.key)

    def __repr__(self):
        return str(self.key)


class AdjNode:
    def __init__(self, vertex, weight):
        self.v = vertex         # посилання на об'єкт суміжної вершини Vertex
        self.w = weight         # вага ребра w(u, v)
        self.next = NIL         # вказівник на наступний вузол списку


class AdjLinkedList:
    def __init__(self):
        self.head = NIL

    def insert_front(self, vertex, weight):
        node = AdjNode(vertex, weight)
        node.next = self.head
        self.head = node

    def __iter__(self):
        curr = self.head
        while curr != NIL:
            yield curr.v
            curr = curr.next


class Graph:
    def __init__(self, n, raw_edges):
        self.V = []
        for i in range(n):
            self.V.append(Vertex(i))

        self.Adj = {}
        for u in self.V:
            self.Adj[u] = AdjLinkedList()

        for edge in raw_edges:
            u = self.V[edge[0]]
            v = self.V[edge[1]]
            w = edge[2]

            self.Adj[u].insert_front(v, w)
            self.Adj[v].insert_front(u, w)


# =====================================================================
# ПСЕВДОКОД ПОШУКУ ВГЛИБ (DFS ТА DFS-VISIT)
# =====================================================================

def DFS(G):
    global time
    for u in G.V:
        u.color = WHITE
        u.pi = NIL
    time = 0
    for u in G.V:
        if u.color == WHITE:
            DFS_Visit(G, u)


def DFS_Visit(G, u):
    global time
    time = time + 1
    u.d = time
    u.color = GRAY
    for v in G.Adj[u]:
        if v.color == WHITE:
            v.pi = u
            DFS_Visit(G, v)
    u.color = BLACK
    time = time + 1
    u.f = time


# =====================================================================
# ЗАПУСК НА ГРАФІ ВАРІАНТА 3
# =====================================================================
if __name__ == "__main__":
    num_vertices = 8
    raw_edges = [
        (0, 2, 0.26), (0, 4, 0.38), (0, 6, 0.58), (0, 7, 0.16),
        (1, 2, 0.36), (1, 3, 0.29), (1, 5, 0.32), (1, 7, 0.19),
        (2, 3, 0.17), (2, 6, 0.40), (2, 7, 0.34),
        (3, 6, 0.52),
        (4, 5, 0.35), (4, 6, 0.93), (4, 7, 0.37),
        (5, 7, 0.28)
    ]

    G = Graph(num_vertices, raw_edges)

    DFS(G)

    print("Результати обходу DFS (мітки часу d / f та попередники pi):")
    for u in G.V:
        print(f"Вершина {u.key}: color = {u.color}, d = {u.d}, f = {u.f}, pi = {u.pi}")