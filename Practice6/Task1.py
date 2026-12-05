NIL = None

# Вхідні дані графа:
# Кількість вершин V = 8 (0..7)
num_vertices = 8

# Список ребер у форматі (u, v, w)
raw_edges = [
    (0, 2, 0.26), (0, 4, 0.38), (0, 6, 0.58), (0, 7, 0.16),
    (1, 2, 0.36), (1, 3, 0.29), (1, 5, 0.32), (1, 7, 0.19),
    (2, 3, 0.17), (2, 6, 0.40), (2, 7, 0.34),
    (3, 6, 0.52),
    (4, 5, 0.35), (4, 6, 0.93), (4, 7, 0.37),
    (5, 7, 0.28)
]


# =====================================================================
# 1. ПЕРЕЛІЧЕННЯ МНОЖИН
# =====================================================================
def build_set_enumeration(n, edges):
    V = set()
    for i in range(n):
        V.add(i)

    E = set()
    for edge in edges:
        # Кожне ребро зберігається як кортеж (u, v, w)
        E.add(edge)

    return V, E


# =====================================================================
# 2. ПЕРЕЛІЧЕННЯ РЕБЕР
# =====================================================================
def build_edge_list(edges):
    edge_list = []
    for edge in edges:
        u = edge[0]
        v = edge[1]
        w = edge[2]
        edge_list.append([u, v, w])
    return edge_list


# =====================================================================
# 3. ВЕКТОРИ СУМІЖНОСТІ
# =====================================================================
def build_adjacency_vectors(n, edges):
    # Спочатку підраховуємо степінь кожної вершини, щоб знайти S
    degrees = [0] * n
    for edge in edges:
        u = edge[0]
        v = edge[1]
        degrees[u] = degrees[u] + 1
        degrees[v] = degrees[v] + 1

    # Знаходимо максимальний степінь S
    S = 0
    for i in range(n):
        if degrees[i] > S:
            S = degrees[i]

    # Створюємо матрицю розміром V x S, заповнену NIL
    vectors = []
    for i in range(n):
        row = [NIL] * S
        vectors.append(row)

    # Масив поточних індексів заповнення для кожного рядка
    pos = [0] * n

    for edge in edges:
        u = edge[0]
        v = edge[1]
        w = edge[2]

        vectors[u][pos[u]] = (v, w)
        pos[u] = pos[u] + 1

        vectors[v][pos[v]] = (u, w)
        pos[v] = pos[v] + 1

    return vectors, S


# =====================================================================
# 4. МАСИВИ СУМІЖНОСТІ
# =====================================================================
def build_adjacency_arrays(n, edges):
    adj_arrays = []
    for i in range(n):
        adj_arrays.append([])

    for edge in edges:
        u = edge[0]
        v = edge[1]
        w = edge[2]

        adj_arrays[u].append((v, w))
        adj_arrays[v].append((u, w))

    return adj_arrays


# =====================================================================
# 5. СПИСКИ СУМІЖНОСТІ
# =====================================================================
class AdjNode:
    def __init__(self, vertex, weight):
        self.v = vertex      # суміжна вершина
        self.w = weight      # вага ребра w(u, v)
        self.next = NIL      # вказівник на наступний вузол


def build_adjacency_lists(n, edges):
    # Масив голів зв'язних списків Adj[0..|V|-1]
    Adj = [NIL] * n

    for edge in edges:
        u = edge[0]
        v = edge[1]
        w = edge[2]

        # Додаємо v у список суміжності вершини u (вставка на початок)
        node_v = AdjNode(v, w)
        node_v.next = Adj[u]
        Adj[u] = node_v

        # Оскільки граф неорієнтований, додаємо u у список вершини v
        node_u = AdjNode(u, w)
        node_u.next = Adj[v]
        Adj[v] = node_u

    return Adj


# =====================================================================
# 6. МАТРИЦЯ СУМІЖНОСТІ
# =====================================================================
def build_adjacency_matrix(n, edges):
    # Створюємо матрицю A розміром |V| x |V|, заповнену нулями
    A = []
    for i in range(n):
        row = [0] * n
        A.append(row)

    for edge in edges:
        u = edge[0]
        v = edge[1]
        w = edge[2]

        # Матриця симетрична (A = A^T)
        A[u][v] = w
        A[v][u] = w

    return A


# =====================================================================
# 7. МАТРИЦЯ ІНЦИДЕНТНОСТІ
# =====================================================================
def build_incidence_matrix(n, edges):
    m = len(edges)

    # Матриця M розміром |V| x |E|, заповнена нулями
    M = []
    for i in range(n):
        row = [0] * m
        M.append(row)

    # Паралельний масив ваг ребер W[0..|E|-1]
    W = [0] * m

    for j in range(m):
        u = edges[j][0]
        v = edges[j][1]
        w = edges[j][2]

        M[u][j] = 1
        M[v][j] = 1
        W[j] = w

    return M, W


# =====================================================================
# ПЕРЕВІРКА ТА ВИВІД РЕЗУЛЬТАТІВ
# =====================================================================
if __name__ == "__main__":
    print("1. Перелічення множин:")
    V_set, E_set = build_set_enumeration(num_vertices, raw_edges)
    print("V =", V_set)
    print("E =", E_set)
    print("-" * 50)

    print("2. Перелічення ребер:")
    E_list = build_edge_list(raw_edges)
    for item in E_list:
        print(item)
    print("-" * 50)

    print("3. Вектори суміжності:")
    adj_vec, max_deg = build_adjacency_vectors(num_vertices, raw_edges)
    print(f"Максимальний степінь S = {max_deg}")
    for i in range(num_vertices):
        print(f"Вершина {i}: {adj_vec[i]}")
    print("-" * 50)

    print("4. Масиви суміжності:")
    adj_arr = build_adjacency_arrays(num_vertices, raw_edges)
    for i in range(num_vertices):
        print(f"Вершина {i}: {adj_arr[i]}")
    print("-" * 50)

    print("5. Списки суміжності (зв'язні списки):")
    Adj_lists = build_adjacency_lists(num_vertices, raw_edges)
    for i in range(num_vertices):
        line = f"Adj[{i}] -> "
        curr = Adj_lists[i]
        while curr != NIL:
            line = line + f"[{curr.v} | w={curr.w}] -> "
            curr = curr.next
        line = line + "NIL"
        print(line)
    print("-" * 50)

    print("6. Матриця суміжності:")
    A_mat = build_adjacency_matrix(num_vertices, raw_edges)
    for row in A_mat:
        print(row)
    print("-" * 50)

    print("7. Матриця інцидентності (8 x 16) та масив ваг:")
    M_mat, weights = build_incidence_matrix(num_vertices, raw_edges)
    for i in range(num_vertices):
        print(f"v{i}: {M_mat[i]}")
    print("Ваги W:", weights)