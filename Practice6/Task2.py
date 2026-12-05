NIL = None


class Vertex:
    def __init__(self, key):
        self.key = key      # номер вершини (0..7)
        self.p = NIL        # вказівник на батьківський вузол (x.p)
        self.rank = 0       # ранг вузла (x.rank)

    def __repr__(self):
        return str(self.key)


class Graph:
    def __init__(self, V, E):
        self.V = V          # множина (список) об'єктів Vertex (G.V)
        self.E = E          # множина (список) пар вершин (u, v) (G.E)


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
# ПСЕВДОКОД ВИЗНАЧЕННЯ ЗВ'ЯЗНИХ КОМПОНЕНТІВ
# =====================================================================

def Connected_Components(G):
    for v in G.V:
        Make_Set(v)
    for (u, v) in G.E:
        if Find_Set(u) != Find_Set(v):
            Union(u, v)


def Same_Component(u, v):
    if Find_Set(u) == Find_Set(v):
        return True
    else:
        return False


# =====================================================================
# ДОПОМІЖНА ФУНКЦІЯ ВИВОДУ СФОРМОВАНИХ КОМПОНЕНТІВ
# =====================================================================

def print_components(G):
    components = {}
    for v in G.V:
        rep = Find_Set(v)
        if rep not in components:
            components[rep] = []
        components[rep].append(v)

    print(f"Кількість зв'язних компонентів: {len(components)}")
    index = 1
    for rep in components:
        print(f"Компонент {index} (представник = {rep.key}): {components[rep]}")
        index = index + 1


# =====================================================================
# ЗАПУСК НА ГРАФІ ВАРІАНТА 3
# =====================================================================
if __name__ == "__main__":
    # Створюємо об'єкти вершин 0..7
    vertices = []
    for i in range(8):
        vertices.append(Vertex(i))

    # Ребра графа варіанта 3 (без ваг, оскільки для зв'язності потрібні пари (u, v))
    raw_edges = [
        (0, 2), (0, 4), (0, 6), (0, 7),
        (1, 2), (1, 3), (1, 5), (1, 7),
        (2, 3), (2, 6), (2, 7),
        (3, 6),
        (4, 5), (4, 6), (4, 7),
        (5, 7)
    ]

    edges = []
    for (u_idx, v_idx) in raw_edges:
        edges.append((vertices[u_idx], vertices[v_idx]))

    G = Graph(vertices, edges)

    # Виконуємо побудову зв'язних компонентів
    Connected_Components(G)

    # Виводимо сформовані зв'язні компоненти
    print_components(G)

    # Перевірка атрибутів кожного вузла після роботи алгоритму
    print("\nСтан вузлів (вершина -> батько x.p, ранг x.rank):")
    for v in G.V:
        print(f"Вершина {v.key}: p = {v.p.key}, rank = {v.rank}")

    # Перевірка процедури Same-Component
    print("\nПеревірка Same_Component:")
    print(f"Same_Component(0, 6) = {Same_Component(vertices[0], vertices[6])}")
    print(f"Same_Component(3, 4) = {Same_Component(vertices[3], vertices[4])}")