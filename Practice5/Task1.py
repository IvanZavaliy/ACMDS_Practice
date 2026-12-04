NIL = None


class Node:
    def __init__(self, key):
        self.key = key
        self.left = NIL
        self.right = NIL
        self.p = NIL


class BinarySearchTree:
    def __init__(self):
        self.root = NIL


# Центрований (симетричний) обхід дерева
def Inorder_Tree_Walk(x):
    if x != NIL:
        Inorder_Tree_Walk(x.left)
        print(x.key, end=" ")
        Inorder_Tree_Walk(x.right)


# Рекурсивний пошук
def Tree_Search(x, k):
    if x == NIL or k == x.key:
        return x
    if k < x.key:
        return Tree_Search(x.left, k)
    else:
        return Tree_Search(x.right, k)


# Ітеративний пошук
def Iterative_Tree_Search(x, k):
    while x != NIL and k != x.key:
        if k < x.key:
            x = x.left
        else:
            x = x.right
    return x


# Пошук мінімуму
def Tree_Minimum(x):
    while x.left != NIL:
        x = x.left
    return x


# Пошук максимуму
def Tree_Maximum(x):
    while x.right != NIL:
        x = x.right
    return x


# Пошук наступного елемента
def Tree_Successor(x):
    if x.right != NIL:
        return Tree_Minimum(x.right)
    y = x.p
    while y != NIL and x == y.right:
        x = y
        y = y.p
    return y


# Пошук попереднього елемента
def Tree_Predecessor(x):
    if x.left != NIL:
        return Tree_Maximum(x.left)
    y = x.p
    while y != NIL and x == y.left:
        x = y
        y = y.p
    return y


# Вставка елемента
def Tree_Insert(T, z):
    y = NIL
    x = T.root
    while x != NIL:
        y = x
        if z.key < x.key:
            x = x.left
        else:
            x = x.right
    z.p = y
    if y == NIL:
        T.root = z
    elif z.key < y.key:
        y.left = z
    else:
        y.right = z


# Підпрограма заміни піддерева
def Transplant(T, u, v):
    if u.p == NIL:
        T.root = v
    elif u == u.p.left:
        u.p.left = v
    else:
        u.p.right = v
    if v != NIL:
        v.p = u.p


# Видалення елемента
def Tree_Delete(T, z):
    if z.left == NIL:
        Transplant(T, z, z.right)
    elif z.right == NIL:
        Transplant(T, z, z.left)
    else:
        y = Tree_Minimum(z.right)
        if y.p != z:
            Transplant(T, y, y.right)
            y.right = z.right
            y.right.p = y
        Transplant(T, z, y)
        y.left = z.left
        y.left.p = y


# ==========================================
# Демонстрація роботи всіх операцій
# ==========================================
if __name__ == "__main__":
    # Побудова дерева з вхідного масиву (приклад дерева зі слайду 9 лекції 5.1)
    input_array = [15, 6, 18, 3, 7, 17, 20, 2, 4, 13, 9]
    T = BinarySearchTree()

    for value in input_array:
        Tree_Insert(T, Node(value))

    print("1. Центрований обхід (Inorder-Tree-Walk):")
    Inorder_Tree_Walk(T.root)
    print("\n")

    # Пошук існуючого та неіснуючого ключів
    k_exist = 13
    k_missing = 10
    res_rec = Tree_Search(T.root, k_exist)
    res_iter = Iterative_Tree_Search(T.root, k_exist)
    res_miss = Iterative_Tree_Search(T.root, k_missing)

    print(f"2. Пошук ключа {k_exist}:")
    print(f"   Рекурсивний (Tree-Search): знайдено вузол із ключем {res_rec.key if res_rec != NIL else 'NIL'}")
    print(f"   Ітеративний (Iterative-Tree-Search): знайдено вузол із ключем {res_iter.key if res_iter != NIL else 'NIL'}")
    print(f"   Пошук неіснуючого ключа {k_missing}: {res_miss}\n")

    # Мінімум та максимум
    min_node = Tree_Minimum(T.root)
    max_node = Tree_Maximum(T.root)
    print(f"3. Мінімальний ключ (Tree-Minimum): {min_node.key}")
    print(f"   Максимальний ключ (Tree-Maximum): {max_node.key}\n")

    # Наступний та попередній елементи
    node_13 = Tree_Search(T.root, 13)
    succ_13 = Tree_Successor(node_13)
    pred_13 = Tree_Predecessor(node_13)

    node_15 = Tree_Search(T.root, 15)
    succ_15 = Tree_Successor(node_15)
    pred_15 = Tree_Predecessor(node_15)

    print("4. Пошук наступного та попереднього елементів:")
    print(f"   Для вузла 13 (без правого піддерева): Successor = {succ_13.key}, Predecessor = {pred_13.key}")
    print(f"   Для кореня 15 (з обома піддеревами): Successor = {succ_15.key}, Predecessor = {pred_15.key}\n")

    # Вставка нового елемента
    print("5. Вставка нового елемента 10 (Tree-Insert):")
    Tree_Insert(T, Node(10))
    Inorder_Tree_Walk(T.root)
    print("\n")

    # Видалення елементів (усі 3 випадки зі слайду 15-16)
    print("6. Видалення елементів (Tree-Delete):")

    # Випадок 1: видалення листка (вузол 4)
    node_to_del = Tree_Search(T.root, 4)
    Tree_Delete(T, node_to_del)
    print("   Після видалення листка 4:           ", end="")
    Inorder_Tree_Walk(T.root)
    print()

    # Випадок 2: видалення вузла з одним дочірнім вузлом (вузол 7)
    node_to_del = Tree_Search(T.root, 7)
    Tree_Delete(T, node_to_del)
    print("   Після видалення вузла 7 (1 дитина): ", end="")
    Inorder_Tree_Walk(T.root)
    print()

    # Випадок 3: видалення вузла з двома дочірніми вузлами (корінь 15)
    node_to_del = Tree_Search(T.root, 15)
    Tree_Delete(T, node_to_del)
    print("   Після видалення кореня 15 (2 дітей):", end="")
    Inorder_Tree_Walk(T.root)
    print()