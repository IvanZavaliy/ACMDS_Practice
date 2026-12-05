NIL = None


# =====================================================================
# СТРУКТУРИ ДАНИХ ГРАФА ТА НЕПЕРЕТИННИХ МНОЖИН
# =====================================================================

class Vertex:
    def __init__(self, key):
        self.key = key      # номер вершини (0..7)
        self.p = NIL        # вказівник на батьківський вузол (x.p)
        self.rank = 0       # ранг вузла (x.rank)

    def __str__(self):
        return str(self.key)

    def __repr__(self):
        return str(self.key)


class Graph:
    def __init__(self, V, E):
        self.V = V          # множина (список) об'єктів Vertex (G.V)
        self.E = E          # множина (список) ребер у вигляді пар (u, v) (G.E)


# =====================================================================
# ПСЕВДОКОД СИСТЕМИ НЕПЕРЕТИННИХ МНОЖИН
# =====================================================================

def Make_Set(x):
    x.p = x
    x.rank = 0


def Union(x, y):
    Link(Find_Set(x), Find_Set(y))


def Link(x, y):
    if x.rank > y.rank:
        y.p = x
    else:
        x.p = y
        if x.rank == y.rank:
            y.rank = y.rank + 1


def Find_Set(x):
    if x != x.p:
        x.p = Find_Set(x.p)
    return x.p


# =====================================================================
# ПСЕВДОКОД АЛГОРИТМУ КРУСКАЛА (MST-KRUSKAL)
# =====================================================================

def MST_Kruskal(G, w):
    A = set()
    for v in G.V:
        Make_Set(v)
    sorted_E = sort_edges_by_weight(G.E, w)
    for (u, v) in sorted_E:
        if Find_Set(u) != Find_Set(v):
            A = A.union({(u, v)})
            Union(u, v)
    return A


def sort_edges_by_weight(E, w):
    # Просте сортування вибором (Selection Sort) у неспадному порядку за вагою w
    edges = []
    for edge in E:
        edges.append(edge)

    n = len(edges)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if w[edges[j]] < w[edges[min_idx]]:
                min_idx = j
        temp = edges[i]
        edges[i] = edges[min_idx]
        edges[min_idx] = temp

    return edges


# =====================================================================
# ЗАПУСК НА ГРАФІ ВАРІАНТА 3
# =====================================================================
if __name__ == "__main__":
    # Створюємо вершини 0..7
    vertices = []
    for i in range(8):
        vertices.append(Vertex(i))

    # Вхідні ребра варіанта 3: (u, v, вага)
    raw_edges = [
        (0, 2, 0.26), (0, 4, 0.38), (0, 6, 0.58), (0, 7, 0.16),
        (1, 2, 0.36), (1, 3, 0.29), (1, 5, 0.32), (1, 7, 0.19),
        (2, 3, 0.17), (2, 6, 0.40), (2, 7, 0.34),
        (3, 6, 0.52),
        (4, 5, 0.35), (4, 6, 0.93), (4, 7, 0.37),
        (5, 7, 0.28)
    ]

    edges = []
    w = {}
    for (u_idx, v_idx, weight) in raw_edges:
        u = vertices[u_idx]
        v = vertices[v_idx]
        edge = (u, v)
        edges.append(edge)
        w[edge] = weight

    G = Graph(vertices, edges)

    # Виконуємо алгоритм Крускала
    mst_edges = MST_Kruskal(G, w)

    # Виводимо результат (у порядку зростання ваги для зручності читання)
    ordered_mst = sort_edges_by_weight(mst_edges, w)
    total_weight = 0.0

    print("Ребра мінімального кістякового дерева (алгоритм Крускала):")
    for (u, v) in ordered_mst:
        print(f"({u.key}, {v.key}) — вага: {w[(u, v)]}")
        total_weight = total_weight + w[(u, v)]

    print(f"Загальна вага МКД: {round(total_weight, 2)}")