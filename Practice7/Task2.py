import heapq

NIL = None


class Vertex:
    def __init__(self, name):
        self.name = name
        self.d = float('inf')
        self.pi = NIL

    def __repr__(self):
        return self.name


class Graph:
    def __init__(self):
        self.V = []
        self.Adj = {}
        self.weights = {}

    def add_vertex(self, vertex):
        self.V.append(vertex)
        self.Adj[vertex] = []

    def add_undirected_edge(self, u, v, weight):
        # Кожне місто з'єднане з сусідніми містами в обох напрямках
        self.Adj[u].append(v)
        self.weights[(u, v)] = weight
        self.Adj[v].append(u)
        self.weights[(v, u)] = weight

    def w(self, u, v):
        return self.weights[(u, v)]


class MinPriorityQueue:
    """Обгортка над вбудованим модулем heapq для імітації операцій Q з псевдокоду."""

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
# ПРОЦЕДУРИ ЗА ПСЕВДОКОДОМ
# =========================================================

def initialize_single_source(G, s):
    for v in G.V:
        v.d = float('inf')
        v.pi = NIL
    s.d = 0


def relax(u, v, w, Q):
    if v.d > u.d + w(u, v):
        v.d = u.d + w(u, v)
        v.pi = u
        Q.decrease_key(v)  # неявний виклик Decrease-Key у процедурі Relax


def dijkstra(G, w, s):
    initialize_single_source(G, s)
    S = set()
    Q = MinPriorityQueue(G.V)
    while not Q.is_empty(S):
        u = Q.extract_min(S)
        S = S | {u}
        for v in G.Adj[u]:
            relax(u, v, w, Q)


def print_path(G, s, v):
    if v == s:
        print(s.name, end="")
    elif v.pi == NIL:
        print(f"no path from {s.name} to {v.name} exists", end="")
    else:
        print_path(G, s, v.pi)
        print(f" -> {v.name}", end="")


# =========================================================
# ПОБУДОВА КАРТИ УКРАЇНИ (8 ОБЛАСНИХ ЦЕНТРІВ) ТА ЗАПУСК
# =========================================================

if __name__ == "__main__":
    G = Graph()

    # 8 крупних обласних центрів України
    kyiv = Vertex("Київ")
    kharkiv = Vertex("Харків")
    dnipro = Vertex("Дніпро")
    zaporizhzhia = Vertex("Запоріжжя")
    mykolaiv = Vertex("Миколаїв")
    odesa = Vertex("Одеса")
    vinnytsia = Vertex("Вінниця")
    lviv = Vertex("Львів")

    cities = [kyiv, kharkiv, dnipro, zaporizhzhia, mykolaiv, odesa, vinnytsia, lviv]
    for city in cities:
        G.add_vertex(city)

    # Кожне місто зв'язане лише з двома іншими містами (кілометраж автошляхами)
    G.add_undirected_edge(kyiv, kharkiv, 480)
    G.add_undirected_edge(kharkiv, dnipro, 220)
    G.add_undirected_edge(dnipro, zaporizhzhia, 85)
    G.add_undirected_edge(zaporizhzhia, mykolaiv, 320)
    G.add_undirected_edge(mykolaiv, odesa, 130)
    G.add_undirected_edge(odesa, vinnytsia, 420)
    G.add_undirected_edge(vinnytsia, lviv, 370)
    G.add_undirected_edge(lviv, kyiv, 540)

    # Перевірка умови: кожне місто має рівно 2 зв'язки
    print("Перевірка зв'язків міст (G.Adj):")
    for city in G.V:
        neighbors = [f"{n.name} ({G.w(city, n)} км)" for n in G.Adj[city]]
        print(f"  {city.name:<12} -> {', '.join(neighbors)}")

    # Пошук найкоротшого маршруту між двома містами (наприклад, Київ -> Одеса)
    source = kyiv
    destination = odesa

    dijkstra(G, G.w, source)

    print(f"\nНайкоротший маршрут з м. {source.name} до м. {destination.name}:")
    print(f"Відстань: {destination.d} км")
    print("Маршрут:  ", end="")
    print_path(G, source, destination)
    print()