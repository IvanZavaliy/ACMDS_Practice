NIL = None
WHITE = "WHITE"
GRAY = "GRAY"
BLACK = "BLACK"
INF = float("inf")


# =====================================================================
# СТРУКТУРИ ДАНИХ ГРАФА
# =====================================================================

class Vertex:
    def __init__(self, key):
        self.key = key          # номер вершини (0..7)
        self.color = WHITE      # колір вершини (u.color)
        self.d = INF            # відстань від джерела s (u.d)
        self.pi = NIL           # попередник у дереві BFS (u.π)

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
    """Однозв'язний список суміжності із задачі 1"""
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

        # Словник G.Adj[u] зіставляє кожній вершині u її зв'язний список суміжності
        self.Adj = {}
        for u in self.V:
            self.Adj[u] = AdjLinkedList()

        # Заповнення списків суміжності (граф неорієнтований)
        for edge in raw_edges:
            u = self.V[edge[0]]
            v = self.V[edge[1]]
            w = edge[2]

            self.Adj[u].insert_front(v, w)
            self.Adj[v].insert_front(u, w)


# =====================================================================
# ОПЕРАЦІЇ З ЧЕРГОЮ Q
# =====================================================================

def Enqueue(Q, x):
    Q.append(x)


def Dequeue(Q):
    return Q.pop(0)


# =====================================================================
# ПСЕВДОКОД ПОШУКУ В ШИРИНУ ТА ВИВОДУ ШЛЯХУ
# =====================================================================

def BFS(G, s):
    for u in G.V:
        if u != s:
            u.color = WHITE
            u.d = INF
            u.pi = NIL
    s.color = GRAY
    s.d = 0
    s.pi = NIL
    Q = []
    Enqueue(Q, s)
    while len(Q) != 0:
        u = Dequeue(Q)
        for v in G.Adj[u]:
            if v.color == WHITE:
                v.color = GRAY
                v.d = u.d + 1
                v.pi = u
                Enqueue(Q, v)
        u.color = BLACK


def Print_Path(G, s, v):
    if v == s:
        print(s)
    elif v.pi == NIL:
        print(f'Шлях з "{s}" у "{v}" відсутній')
    else:
        Print_Path(G, s, v.pi)
        print(v)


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

    # Початкова вершина (джерело) s = 0
    source = G.V[0]
    BFS(G, source)

    print(f"Результати обходу BFS з початкової вершини s = {source}:")
    for u in G.V:
        print(f"Вершина {u.key}: color = {u.color}, d = {u.d}, pi = {u.pi}")

    print("-" * 50)
    target = G.V[3]
    print(f"Найкоротший шлях (за кількістю ребер) з {source} у {target}:")
    Print_Path(G, source, target)