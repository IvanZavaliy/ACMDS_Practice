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
        self.E = []
        self.weights = {}

    def add_vertex(self, vertex):
        self.V.append(vertex)

    def add_undirected_edge(self, u, v, weight):
        # Неорієнтоване ребро подаємо як два орієнтовані ребра (u, v) та (v, u)
        self.E.append((u, v))
        self.weights[(u, v)] = weight
        self.E.append((v, u))
        self.weights[(v, u)] = weight

    def w(self, u, v):
        return self.weights[(u, v)]


# =========================================================
# ПРОЦЕДУРИ ЗА ПСЕВДОКОДОМ
# =========================================================

def initialize_single_source(G, s):
    for v in G.V:
        v.d = float('inf')
        v.pi = NIL
    s.d = 0


def relax(u, v, w):
    if v.d > u.d + w(u, v):
        v.d = u.d + w(u, v)
        v.pi = u


def bellman_ford(G, w, s):
    initialize_single_source(G, s)
    for i in range(1, len(G.V)):  # від 1 до |G.V| - 1 включно
        for (u, v) in G.E:
            relax(u, v, w)
    for (u, v) in G.E:
        if v.d > u.d + w(u, v):
            return False
    return True


def print_path(G, s, v):
    if v == s:
        print(s.name, end="")
    elif v.pi == NIL:
        print(f"no path from {s.name} to {v.name} exists", end="")
    else:
        print_path(G, s, v.pi)
        print(f" -> {v.name}", end="")


# =========================================================
# ПОБУДОВА ГРАФА ТА ЗАПУСК (ВАРІАНТ 3: Harwich)
# =========================================================

if __name__ == "__main__":
    G = Graph()

    # Створення вершин
    blaxhall = Vertex("Blaxhall")
    dunwich = Vertex("Dunwich")
    harwich = Vertex("Harwich")
    feering = Vertex("Feering")
    tiptree = Vertex("Tiptree")
    clacton = Vertex("Clacton")
    maldon = Vertex("Maldon")

    for city in [blaxhall, dunwich, harwich, feering, tiptree, clacton, maldon]:
        G.add_vertex(city)

    # Додавання зважених ребер згідно зі схемою
    G.add_undirected_edge(blaxhall, dunwich, 15)
    G.add_undirected_edge(blaxhall, harwich, 40)
    G.add_undirected_edge(blaxhall, feering, 46)
    G.add_undirected_edge(dunwich, harwich, 53)
    G.add_undirected_edge(harwich, tiptree, 31)
    G.add_undirected_edge(harwich, clacton, 17)
    G.add_undirected_edge(feering, tiptree, 3)
    G.add_undirected_edge(feering, maldon, 11)
    G.add_undirected_edge(tiptree, clacton, 29)
    G.add_undirected_edge(tiptree, maldon, 8)
    G.add_undirected_edge(clacton, maldon, 40)

    # Джерело за варіантом 3
    s = harwich

    has_no_negative_cycle = bellman_ford(G, G.w, s)
    print(f"Результат роботи Bellman-Ford: {has_no_negative_cycle}\n")

    if has_no_negative_cycle:
        print(f"Найкоротші шляхи з вершини {s.name}:")
        for v in G.V:
            print(f"До {v.name:<10} | Вага (v.d) = {v.d:<4} | Шлях: ", end="")
            print_path(G, s, v)
            print()