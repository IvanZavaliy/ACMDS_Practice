import heapq

NIL = None
INF = float('inf')


class Vertex:
    def __init__(self, index, name=None):
        self.index = index
        self.name = str(index) if name is None else name
        self.d = INF
        self.pi = NIL

    def __repr__(self):
        return self.name


class Graph:
    def __init__(self):
        self.V = []
        self.E = []
        self.Adj = {}
        self.weights = {}

    def add_vertex(self, vertex):
        self.V.append(vertex)
        self.Adj[vertex] = []

    def add_directed_edge(self, u, v, weight):
        self.E.append((u, v))
        self.Adj[u].append(v)
        self.weights[(u, v)] = weight

    def w(self, u, v):
        return self.weights[(u, v)]


class MinPriorityQueue:
    """Обгортка над heapq для імітації черги з пріоритетами Q у алгоритмі Дейкстри."""

    def __init__(self, vertices):
        self._heap = []
        self._counter = 0
        for v in vertices:
            heapq.heappush(self._heap, (v.d, self._counter, v))
            self._counter += 1

    def is_empty(self, S):
        while self._heap and (self._heap[0][2] in S or self._heap[0][0] != self._heap[0][2].d):
            heapq.heappop(self._heap)
        return len(self._heap) == 0

    def extract_min(self, S):
        while self._heap:
            d, _, u = heapq.heappop(self._heap)
            if u not in S and d == u.d:
                return u
        return NIL

    def decrease_key(self, v):
        heapq.heappush(self._heap, (v.d, self._counter, v))
        self._counter += 1


# =========================================================
# БАЗОВІ ПРОЦЕДУРИ ЗА ПСЕВДОКОДОМ
# =========================================================

def initialize_single_source(G, s):
    for v in G.V:
        v.d = INF
        v.pi = NIL
    s.d = 0


def relax_bellman_ford(u, v, w):
    if v.d > u.d + w(u, v):
        v.d = u.d + w(u, v)
        v.pi = u


def bellman_ford(G, w, s):
    initialize_single_source(G, s)
    for i in range(1, len(G.V)):
        for (u, v) in G.E:
            relax_bellman_ford(u, v, w)
    for (u, v) in G.E:
        if v.d > u.d + w(u, v):
            return False
    return True


def relax_dijkstra(u, v, w, Q):
    if v.d > u.d + w(u, v):
        v.d = u.d + w(u, v)
        v.pi = u
        Q.decrease_key(v)


def dijkstra(G, w, s):
    initialize_single_source(G, s)
    S = set()
    Q = MinPriorityQueue(G.V)
    while not Q.is_empty(S):
        u = Q.extract_min(S)
        S = S | {u}
        for v in G.Adj[u]:
            relax_dijkstra(u, v, w, Q)


# =========================================================
# АЛГОРИТМ ДЖОНСОНА (CLRS 25.3)
# =========================================================

def johnson(G, w):
    # 1. Побудова нового графа G' = (V ∪ {s}, E ∪ {(s, v) : v ∈ G.V})
    G_prime = Graph()
    s = Vertex(0, "s")
    G_prime.add_vertex(s)

    for v in G.V:
        G_prime.add_vertex(v)

    for (u, v) in G.E:
        G_prime.add_directed_edge(u, v, w(u, v))

    for v in G.V:
        G_prime.add_directed_edge(s, v, 0)

    # 2-3. Перевірка на від'ємні цикли за допомогою Беллмана-Форда
    if bellman_ford(G_prime, G_prime.w, s) == False:
        print("the input graph contains a negative-weight cycle")
        return NIL
    else:
        # 4-5. Збереження значень потенціалів h(v) = δ(s, v)
        h = {}
        for v in G_prime.V:
            h[v] = v.d

        # 6-7. Перезважування ребер: w_hat(u, v) = w(u, v) + h(u) - h(v)
        w_hat_weights = {}
        for (u, v) in G_prime.E:
            w_hat_weights[(u, v)] = G_prime.w(u, v) + h[u] - h[v]

        def w_hat(u, v):
            return w_hat_weights[(u, v)]

        # 8. Створення нової матриці D розміром n x n (індексація 1..n)
        n = len(G.V)
        D = []
        for i in range(n + 1):
            row = []
            for j in range(n + 1):
                row.append(INF)
            D.append(row)

        # Додатково зберігаємо дерева найкоротших шляхів для демонстрації відновлення маршрутів
        all_pi = {}

        # 9-12. Запуск Дейкстри з кожної вершини u ∈ G.V та відновлення справжніх відстаней d_uv
        for u in G.V:
            dijkstra(G, w_hat, u)
            all_pi[u] = {}
            for v in G.V:
                D[u.index][v.index] = v.d + h[v] - h[u]
                all_pi[u][v] = v.pi

        return D, h, w_hat_weights, all_pi


# =========================================================
# ДОПОМІЖНІ ФУНКЦІЇ ВИВЕДЕННЯ ТА ДЕМОНСТРАЦІЯ
# =========================================================

def print_path(all_pi, s, v):
    if v == s:
        print(s.name, end="")
    elif all_pi[s][v] == NIL:
        print(f"no path from {s.name} to {v.name} exists", end="")
    else:
        print_path(all_pi, s, all_pi[s][v])
        print(f" -> {v.name}", end="")


def print_matrix(D, n, title):
    print(f"\n{title}:")
    header = "     " + "".join(f"{j:>6}" for j in range(1, n + 1))
    print(header)
    print("    " + "-" * (6 * n + 1))
    for i in range(1, n + 1):
        row_str = f"{i:>2} | "
        for j in range(1, n + 1):
            val = D[i][j]
            if val == INF:
                row_str += f"{'∞':>6}"
            else:
                row_str += f"{val:>6}"
        print(row_str)


if __name__ == "__main__":
    G = Graph()

    # Створення 5 вершин з індексами 1..5
    v1 = Vertex(1)
    v2 = Vertex(2)
    v3 = Vertex(3)
    v4 = Vertex(4)
    v5 = Vertex(5)

    for v in [v1, v2, v3, v4, v5]:
        G.add_vertex(v)

    # Орієнтовані ребра з CLRS (розділ 25.3)
    edges = [
        (v1, v2, 3),
        (v1, v3, 8),
        (v1, v5, -4),
        (v2, v4, 1),
        (v2, v5, 7),
        (v3, v2, 4),
        (v4, v1, 2),
        (v4, v3, -5),
        (v5, v4, 6),
    ]

    for u, v, weight in edges:
        G.add_directed_edge(u, v, weight)

    result = johnson(G, G.w)

    if result != NIL:
        D, h, w_hat_weights, all_pi = result

        print("Обчислені потенціали вершин h(v) = δ(s, v):")
        for v in G.V:
            print(f"  h({v.name}) = {h[v]}")

        print("\nПерезважені ребра ŵ(u, v) = w(u, v) + h(u) - h(v) (усі >= 0):")
        for (u, v) in G.E:
            print(f"  ŵ({u.name}, {v.name}) = {G.w(u, v):>2} + ({h[u]:>2}) - ({h[v]:>2}) = {w_hat_weights[(u, v)]}")

        print_matrix(D, len(G.V), "Матриця найкоротших відстаней D (алгоритм Джонсона)")

        print("\nПриклад відновлення найкоротших шляхів з вершини 1:")
        for v in G.V:
            print(f"З 1 у {v.name} (вага = {D[1][v.index]:>3}): ", end="")
            print_path(all_pi, v1, v)
            print()