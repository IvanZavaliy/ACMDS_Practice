import heapq

NIL = None
INF = float("inf")


# =====================================================================
# СТРУКТУРИ ДАНИХ ГРАФА (ВАРІАНТ 3)
# =====================================================================

class Vertex:
    def __init__(self, vertex_id):
        self.id = vertex_id     # номер вершини (0..7)
        self.key = INF          # мінімальна вага ребра до дерева (u.key)
        self.pi = NIL           # батько в мінімальному кістяковому дереві (u.π)

    def __lt__(self, other):
        # Порівняння вершин у незростаючій/неспадній піраміді за атрибутом key
        if self.key != other.key:
            return self.key < other.key
        return self.id < other.id

    def __str__(self):
        return str(self.id)

    def __repr__(self):
        return str(self.id)


class AdjNode:
    def __init__(self, vertex, weight):
        self.v = vertex         # суміжна вершина Vertex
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

        # Вагова функція w(u, v)
        self.w = {}

        for edge in raw_edges:
            u = self.V[edge[0]]
            v = self.V[edge[1]]
            weight = edge[2]

            self.Adj[u].insert_front(v, weight)
            self.Adj[v].insert_front(u, weight)

            # Оскільки граф неорієнтований, записуємо вагу в обох напрямках
            self.w[(u, v)] = weight
            self.w[(v, u)] = weight


# =====================================================================
# ЧЕРГА З ПРІОРИТЕТАМИ Q НА БАЗІ НЕПАДНОЇ ПІРАМІДИ (BUILD-MIN-HEAP)
# =====================================================================

class MinPriorityQueue:
    def __init__(self, vertices):
        self.heap = []
        self.in_queue = set()
        for v in vertices:
            self.heap.append(v)
            self.in_queue.add(v)
        # Процедура Build-Min-Heap (перетворення списку на неспадна піраміду)
        heapq.heapify(self.heap)

    def __contains__(self, v):
        # Перевірка v ∈ Q за час O(1) (згідно зі слайдом 17 лекції 6.4)
        return v in self.in_queue

    def __len__(self):
        return len(self.heap)


def Extract_Min(Q):
    u = heapq.heappop(Q.heap)
    Q.in_queue.remove(u)
    return u


def Decrease_Key(Q, v, new_key):
    v.key = new_key
    # Відновлення властивості неспадної піраміди після зменшення ключа
    heapq.heapify(Q.heap)


# =====================================================================
# ПСЕВДОКОД АЛГОРИТМУ ПРІМА (MST-PRIM)
# =====================================================================

def MST_Prim(G, w, r):
    for u in G.V:
        u.key = INF
        u.pi = NIL
    r.key = 0
    Q = MinPriorityQueue(G.V)
    while len(Q) != 0:
        u = Extract_Min(Q)
        for v in G.Adj[u]:
            if v in Q and w[(u, v)] < v.key:
                v.pi = u
                Decrease_Key(Q, v, w[(u, v)])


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

    # Обираємо кореневу вершину r = 0
    root = G.V[0]
    MST_Prim(G, G.w, root)

    print(f"Мінімальне кістякове дерево (алгоритм Пріма, корінь r = {root.id}):")
    total_weight = 0.0
    for v in G.V:
        if v.pi != NIL:
            edge_weight = G.w[(v.pi, v)]
            print(f"Ребро ({v.pi.id}, {v.id}) — вага: {edge_weight}")
            total_weight = total_weight + edge_weight

    print(f"Загальна вага МКД: {round(total_weight, 2)}")