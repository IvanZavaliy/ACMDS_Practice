NIL = None
WHITE = "WHITE"
GRAY = "GRAY"
BLACK = "BLACK"


# =====================================================================
# СТРУКТУРИ ДАНИХ ГРАФА (ВАРІАНТ 3)
# =====================================================================

class Vertex:
    def __init__(self, key):
        self.key = key
        self.color = WHITE
        self.pi = NIL

    def __str__(self):
        return str(self.key)

    def __repr__(self):
        return str(self.key)


class AdjNode:
    def __init__(self, vertex, weight):
        self.v = vertex
        self.w = weight
        self.next = NIL


class AdjLinkedList:
    def __init__(self):
        self.head = NIL

    def insert_back(self, vertex, weight):
        node = AdjNode(vertex, weight)
        if self.head == NIL:
            self.head = node
        else:
            curr = self.head
            while curr.next != NIL:
                curr = curr.next
            curr.next = node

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
            self.Adj[u].insert_back(v, w)
            self.Adj[v].insert_back(u, w)


def reset_graph(G):
    for u in G.V:
        u.color = WHITE
        u.pi = NIL


def get_tree_edges(G):
    edges = []
    for v in G.V:
        if v.pi != NIL:
            edges.append((v.pi.key, v.key))
    return edges


# =====================================================================
# 1. СТАНДАРТНИЙ BFS (НА ЧЕРЗІ Q)
# =====================================================================

def BFS_Queue(G, s):
    reset_graph(G)
    order = []

    s.color = GRAY
    Q = []
    Q.append(s)                  # Enqueue(Q, s)

    while len(Q) != 0:
        u = Q.pop(0)             # Dequeue(Q)
        order.append(u.key)
        for v in G.Adj[u]:
            if v.color == WHITE:
                v.color = GRAY
                v.pi = u
                Q.append(v)      # Enqueue(Q, v)
        u.color = BLACK

    return order, get_tree_edges(G)


# =====================================================================
# 2. НЕКОРЕКТНИЙ «DFS» (ЗАМІНА ЧЕРГИ НА СТЕК У BFS)
# =====================================================================

def Naive_Stack_Traversal(G, s):
    reset_graph(G)
    order = []

    s.color = GRAY
    S = []
    S.append(s)                  # Push(S, s)

    while len(S) != 0:
        u = S.pop()              # Pop(S) — єдина зміна порівняно з BFS
        order.append(u.key)
        for v in G.Adj[u]:
            if v.color == WHITE:
                v.color = GRAY   # Помилка: фіксуємо батька занадто рано
                v.pi = u
                S.append(v)      # Push(S, v)
        u.color = BLACK

    return order, get_tree_edges(G)


# =====================================================================
# 3. ЕТАЛОННИЙ РЕКУРСИВНИЙ DFS (ІЗ ЗАВДАННЯ 4)
# =====================================================================

def Recursive_DFS(G, s):
    reset_graph(G)
    order = []

    def DFS_Visit(u):
        u.color = GRAY
        order.append(u.key)
        for v in G.Adj[u]:
            if v.color == WHITE:
                v.pi = u
                DFS_Visit(v)
        u.color = BLACK

    DFS_Visit(s)
    return order, get_tree_edges(G)


# =====================================================================
# 4. КОРЕКТНИЙ ІТЕРАТИВНИЙ DFS №1 (ВІДКЛАДЕНА ПЕРЕВІРКА ПРИ POP)
# =====================================================================

def Iterative_DFS_Delayed(G, s):
    reset_graph(G)
    order = []

    # Зберігаємо пари (вершина u, потенційний батько p)
    S = []
    S.append((s, NIL))

    while len(S) != 0:
        (u, parent) = S.pop()
        if u.color == WHITE:
            u.color = GRAY
            u.pi = parent
            order.append(u.key)
            # Додаємо сусідів у стек; перевірка WHITE відбудеться при їх вилученні
            for v in G.Adj[u]:
                if v.color == WHITE:
                    S.append((v, u))

    return order, get_tree_edges(G)


# =====================================================================
# 5. КОРЕКТНИЙ ІТЕРАТИВНИЙ DFS №2 (СТЕК ВКАЗІВНИКІВ НА ВУЗЛИ AdjNode)
# =====================================================================

def Iterative_DFS_Pointers(G, s):
    reset_graph(G)
    order = []

    s.color = GRAY
    order.append(s.key)

    # У стеку зберігаємо (вершина u, поточний вузол списку суміжності curr_node)
    S = []
    S.append([s, G.Adj[s].head])

    while len(S) != 0:
        top = S[len(S) - 1]      # Верхній елемент стека без видалення
        u = top[0]
        curr_node = top[1]

        if curr_node != NIL:
            # Зсуваємо вказівник на наступного сусіда для майбутніх кроків
            top[1] = curr_node.next
            v = curr_node.v
            if v.color == WHITE:
                v.color = GRAY
                v.pi = u
                order.append(v.key)
                S.append([v, G.Adj[v].head])
        else:
            u.color = BLACK
            S.pop()

    return order, get_tree_edges(G)


# =====================================================================
# ПОРІВНЯЛЬНИЙ ЗАПУСК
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
    start = G.V[0]

    algorithms = [
        ("1. Стандартний BFS (черга)", BFS_Queue),
        ("2. Наївний обхід зі стеком (НЕ DFS!)", Naive_Stack_Traversal),
        ("3. Рекурсивний DFS (еталон)", Recursive_DFS),
        ("4. Ітеративний DFS (відкладена перевірка)", Iterative_DFS_Delayed),
        ("5. Ітеративний DFS (стек вказівників)", Iterative_DFS_Pointers),
    ]

    for name, func in algorithms:
        visit_order, tree = func(G, start)
        print(name)
        print(f"   Порядок обробки: {visit_order}")
        print(f"   Ребра дерева:    {tree}")
        print("-" * 65)