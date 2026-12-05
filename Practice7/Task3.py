NIL = None
INF = float('inf')


def create_matrix(n, fill_value=INF):
    # Створюємо матрицю розміром (n + 1) x (n + 1), щоб індексація 1..n збігалася з псевдокодом
    matrix = []
    for i in range(n + 1):
        row = []
        for j in range(n + 1):
            row.append(fill_value)
        matrix.append(row)
    return matrix


def copy_matrix(M, n):
    new_M = create_matrix(n)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            new_M[i][j] = M[i][j]
    return new_M


def initialize_predecessor_matrix(W, n):
    # Побудова початкової матриці попередників Π^(0) за правилом CLRS 25.2
    Pi_0 = create_matrix(n, NIL)
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i == j or W[i][j] == INF:
                Pi_0[i][j] = NIL
            else:
                Pi_0[i][j] = i
    return Pi_0


# =========================================================
# ПРОЦЕДУРИ ЗА ПСЕВДОКОДОМ (CLRS 25.2)
# =========================================================

def floyd_warshall(W, n):
    # Зберігаємо послідовність матриць D^(0)..D^(n) та Π^(0)..Π^(n) без стиснення до однієї матриці
    D = [None] * (n + 1)
    Pi = [None] * (n + 1)

    D[0] = copy_matrix(W, n)
    Pi[0] = initialize_predecessor_matrix(W, n)

    for k in range(1, n + 1):
        D[k] = create_matrix(n, INF)
        Pi[k] = create_matrix(n, NIL)
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                D[k][i][j] = min(D[k - 1][i][j], D[k - 1][i][k] + D[k - 1][k][j])

                # Оновлення матриці попередників Π^(k) за CLRS 25.2
                if D[k - 1][i][j] <= D[k - 1][i][k] + D[k - 1][k][j]:
                    Pi[k][i][j] = Pi[k - 1][i][j]
                else:
                    Pi[k][i][j] = Pi[k - 1][k][j]

    return D[n], Pi[n], D, Pi


def print_all_pairs_shortest_path(Pi, i, j):
    if i == j:
        print(i, end="")
    elif Pi[i][j] == NIL:
        print(f"no path from {i} to {j} exists", end="")
    else:
        print_all_pairs_shortest_path(Pi, i, Pi[i][j])
        print(f" -> {j}", end="")


# =========================================================
# ДОПОМІЖНА ФУНКЦІЯ ВИВЕДЕННЯ МАТРИЦЬ ТА ДЕМОНСТРАЦІЯ
# =========================================================

def print_matrix(M, n, title):
    print(f"\n{title}:")
    header = "     " + "".join(f"{j:>6}" for j in range(1, n + 1))
    print(header)
    print("    " + "-" * (6 * n + 1))
    for i in range(1, n + 1):
        row_str = f"{i:>2} | "
        for j in range(1, n + 1):
            val = M[i][j]
            if val == INF:
                row_str += f"{'∞':>6}"
            elif val is NIL:
                row_str += f"{'NIL':>6}"
            else:
                row_str += f"{val:>6}"
        print(row_str)


if __name__ == "__main__":
    n = 5
    W = create_matrix(n, INF)

    # Діагональні елементи w_ii = 0
    for i in range(1, n + 1):
        W[i][i] = 0

    # Орієнтовані ребра з CLRS (рис. 25.1 / 25.4), включно з від'ємними вагами
    edges = [
        (1, 2, 3),
        (1, 3, 8),
        (1, 5, -4),
        (2, 4, 1),
        (2, 5, 7),
        (3, 2, 4),
        (4, 1, 2),
        (4, 3, -5),
        (5, 4, 6),
    ]

    for u, v, weight in edges:
        W[u][v] = weight

    D_n, Pi_n, all_D, all_Pi = floyd_warshall(W, n)

    print_matrix(W, n, "Початкова матриця ваг W = D^(0)")
    print_matrix(D_n, n, f"Матриця найкоротших відстаней D^({n})")
    print_matrix(Pi_n, n, f"Матриця попередників Π^({n})")

    print("\nНайкоротші шляхи між усіма парами вершин:")
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print(f"З {i} у {j} (вага = {D_n[i][j]:>3}): ", end="")
            print_all_pairs_shortest_path(Pi_n, i, j)
            print()