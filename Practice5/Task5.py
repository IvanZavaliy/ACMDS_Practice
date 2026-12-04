import math

NIL = None


class Point:
    def __init__(self, x, y, name=""):
        self.x = x          # Широта (Latitude) або координата X
        self.y = y          # Довгота (Longitude) або координата Y
        self.name = name    # Назва міста (супутні дані)


class KDNode:
    def __init__(self, point=NIL, split_line=NIL, axis=NIL, bbox=NIL, left=NIL, right=NIL):
        self.point = point              # Заповнюється тільки для листових вузлів
        self.split_line = split_line    # Значення роздільної прямої l (медіана)
        self.axis = axis                # Дискримінатор: 0 (вісь X) або 1 (вісь Y)
        self.bbox = bbox                # Обмежувальний прямокутник (min_x, max_x, min_y, max_y)
        self.left = left                # Лівий дочірній вузол v_left
        self.right = right              # Правий дочірній вузол v_right

    def is_leaf(self):
        return self.left == NIL and self.right == NIL


# ==========================================
# Допоміжні функції для геометрії та медіани
# ==========================================
def Compute_Bounding_Box(P):
    min_x = P[0].x
    max_x = P[0].x
    min_y = P[0].y
    max_y = P[0].y
    for p in P:
        if p.x < min_x:
            min_x = p.x
        if p.x > max_x:
            max_x = p.x
        if p.y < min_y:
            min_y = p.y
        if p.y > max_y:
            max_y = p.y
    return (min_x, max_x, min_y, max_y)


def Euclidean_Distance(p1, p2):
    return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)


def Distance_To_Bounding_Box(query_point, bbox):
    min_x, max_x, min_y, max_y = bbox
    dx = 0.0
    dy = 0.0
    if query_point.x < min_x:
        dx = min_x - query_point.x
    elif query_point.x > max_x:
        dx = query_point.x - max_x

    if query_point.y < min_y:
        dy = min_y - query_point.y
    elif query_point.y > max_y:
        dy = query_point.y - max_y

    return math.sqrt(dx ** 2 + dy ** 2)


# ==========================================
# Побудова 2D-дерева (за псевдокодом BUILDKDTREE, Лекція 5.3, слайд 11)
# ==========================================
def BuildKDTree(P, depth):
    n = len(P)
    bbox = Compute_Bounding_Box(P)

    # 1. if P contains only one point
    if n == 1:
        # 2. then return a leaf storing this point
        return KDNode(point=P[0], bbox=bbox)

    median_index = (n - 1) // 2

    # 3. else if depth is even
    if depth % 2 == 0:
        # 4. Розбиття вертикальною прямою l через медіану x-координати
        sorted_P = sorted(P, key=lambda pt: pt.x)
        l = sorted_P[median_index].x
        axis = 0

        P_1 = []
        P_2 = []
        for pt in P:
            if pt.x <= l:
                P_1.append(pt)
            else:
                P_2.append(pt)
    else:
        # 5. Розбиття горизонтальною прямою l через медіану y-координати
        sorted_P = sorted(P, key=lambda pt: pt.y)
        l = sorted_P[median_index].y
        axis = 1

        P_1 = []
        P_2 = []
        for pt in P:
            if pt.y <= l:
                P_1.append(pt)
            else:
                P_2.append(pt)

    # 6. v_left <- BUILDKDTREE(P_1, depth + 1)
    v_left = BuildKDTree(P_1, depth + 1)
    # 7. v_right <- BUILDKDTREE(P_2, depth + 1)
    v_right = BuildKDTree(P_2, depth + 1)

    # 8. Create a node v storing l, make v_left the left child of v,
    #    and make v_right the right child of v.
    v = KDNode(split_line=l, axis=axis, bbox=bbox, left=v_left, right=v_right)

    # 9. return v
    return v


# ==========================================
# Пошук найближчого сусіда (з виключенням самої точки запиту)
# ==========================================
def Nearest_Neighbor_Search(node, query_point, best_point=NIL, best_dist=float("inf"), exclude_self=True):
    if node == NIL:
        return best_point, best_dist

    # Відсікання гілки (pruning) за відстанню до обмежувального прямокутника
    if Distance_To_Bounding_Box(query_point, node.bbox) >= best_dist:
        return best_point, best_dist

    # Досягли листка
    if node.is_leaf():
        # Якщо шукаємо сусіда для міста, яке вже є в дереві, пропускаємо його самого
        if exclude_self and node.point.x == query_point.x and node.point.y == query_point.y:
            return best_point, best_dist

        dist = Euclidean_Distance(query_point, node.point)
        if dist < best_dist:
            best_dist = dist
            best_point = node.point
        return best_point, best_dist

    query_coord = query_point.x if node.axis == 0 else query_point.y

    if query_coord <= node.split_line:
        near_child = node.left
        far_child = node.right
    else:
        near_child = node.right
        far_child = node.left

    # 1. Спочатку спускаємося у ближче піддерево
    best_point, best_dist = Nearest_Neighbor_Search(
        near_child, query_point, best_point, best_dist, exclude_self
    )

    # 2. Перевіряємо сусідню область, якщо перетин можливий
    if abs(query_coord - node.split_line) < best_dist:
        best_point, best_dist = Nearest_Neighbor_Search(
            far_child, query_point, best_point, best_dist, exclude_self
        )

    return best_point, best_dist


# ==========================================
# Демонстрація роботи
# ==========================================
if __name__ == "__main__":
    cities = [
        Point(19.0760, 72.8770, "Mumbai"),
        Point(18.5200, 73.8500, "Pune"),
        Point(12.9700, 77.5900, "Bangalore"),
        Point(22.7100, 75.8500, "Indore"),
        Point(28.7040, 77.1000, "Delhi"),
        Point(28.4500, 77.0260, "Gurugram"),
        Point(13.0827, 80.2700, "Chennai"),
    ]

    kd_root = BuildKDTree(cities, depth=0)

    # 1. Пошук найближчого сусіда для міста, яке ВЖЕ Є в дереві (Mumbai -> Pune)
    query_city = cities[0]  # Mumbai (19.0760, 72.8770)
    nearest_1, dist_1 = Nearest_Neighbor_Search(kd_root, query_city, exclude_self=True)
    print(f"1. Запит для існуючого міста: {query_city.name} ({query_city.x}, {query_city.y})")
    print(f"   Найближче інше місто: {nearest_1.name} ({nearest_1.x}, {nearest_1.y}), відстань = {dist_1:.4f}\n")

    # 2. Пошук найближчого міста для Delhi (Delhi -> Gurugram)
    query_delhi = cities[4]  # Delhi (28.7040, 77.1000)
    nearest_2, dist_2 = Nearest_Neighbor_Search(kd_root, query_delhi, exclude_self=True)
    print(f"2. Запит для існуючого міста: {query_delhi.name} ({query_delhi.x}, {query_delhi.y})")
    print(f"   Найближче інше місто: {nearest_2.name} ({nearest_2.x}, {nearest_2.y}), відстань = {dist_2:.4f}\n")

    # 3. Пошук для довільної точки, якої немає в списку
    custom_point = Point(13.0000, 79.0000, "Довільна точка")
    nearest_3, dist_3 = Nearest_Neighbor_Search(kd_root, custom_point, exclude_self=True)
    print(f"3. Запит для довільних координат: ({custom_point.x}, {custom_point.y})")
    print(f"   Найближче місто: {nearest_3.name} ({nearest_3.x}, {nearest_3.y}), відстань = {dist_3:.4f}")