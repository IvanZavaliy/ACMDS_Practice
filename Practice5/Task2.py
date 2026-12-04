RED = "RED"
BLACK = "BLACK"


class Node:
    def __init__(self, key, color=RED):
        self.key = key
        self.color = color
        self.left = None
        self.right = None
        self.p = None


class RedBlackTree:
    def __init__(self):
        # Обмежувач T.nil з кольором BLACK
        self.nil = Node(key=None, color=BLACK)
        self.nil.left = self.nil
        self.nil.right = self.nil
        self.nil.p = self.nil
        self.root = self.nil


# ==========================================
# Повороти
# ==========================================
def Left_Rotate(T, x):
    y = x.right
    x.right = y.left
    if y.left != T.nil:
        y.left.p = x
    y.p = x.p
    if x.p == T.nil:
        T.root = y
    elif x == x.p.left:
        x.p.left = y
    else:
        x.p.right = y
    y.left = x
    x.p = y


# Симетричний правий поворот
def Right_Rotate(T, y):
    x = y.left
    y.left = x.right
    if x.right != T.nil:
        x.right.p = y
    x.p = y.p
    if y.p == T.nil:
        T.root = x
    elif y == y.p.right:
        y.p.right = x
    else:
        y.p.left = x
    x.right = y
    y.p = x


# ==========================================
# Вставка та відновлення властивостей
# ==========================================
def RB_Insert(T, z):
    y = T.nil
    x = T.root
    while x != T.nil:
        y = x
        if z.key < x.key:
            x = x.left
        else:
            x = x.right
    z.p = y
    if y == T.nil:
        T.root = z
    elif z.key < y.key:
        y.left = z
    else:
        y.right = z
    z.left = T.nil
    z.right = T.nil
    z.color = RED
    RB_Insert_Fixup(T, z)


def RB_Insert_Fixup(T, z):
    while z.p.color == RED:
        if z.p == z.p.p.left:
            y = z.p.p.right
            if y.color == RED:
                z.p.color = BLACK
                y.color = BLACK
                z.p.p.color = RED
                z = z.p.p
            else:
                if z == z.p.right:
                    z = z.p
                    Left_Rotate(T, z)
                z.p.color = BLACK
                z.p.p.color = RED
                Right_Rotate(T, z.p.p)
        else:
            y = z.p.p.left
            if y.color == RED:
                z.p.color = BLACK
                y.color = BLACK
                z.p.p.color = RED
                z = z.p.p
            else:
                if z == z.p.left:
                    z = z.p
                    Right_Rotate(T, z)
                z.p.color = BLACK
                z.p.p.color = RED
                Left_Rotate(T, z.p.p)
    T.root.color = BLACK


# ==========================================
# Видалення та відновлення властивостей
# ==========================================
def RB_Transplant(T, u, v):
    if u.p == T.nil:
        T.root = v
    elif u == u.p.left:
        u.p.left = v
    else:
        u.p.right = v
    v.p = u.p


def RB_Delete(T, z):
    y = z
    y_original_color = y.color
    if z.left == T.nil:
        x = z.right
        RB_Transplant(T, z, z.right)
    elif z.right == T.nil:
        x = z.left
        RB_Transplant(T, z, z.left)
    else:
        y = Tree_Minimum(T, z.right)
        y_original_color = y.color
        x = y.right
        if y.p == z:
            x.p = y
        else:
            RB_Transplant(T, y, y.right)
            y.right = z.right
            y.right.p = y
        RB_Transplant(T, z, y)
        y.left = z.left
        y.left.p = y
        y.color = z.color
    if y_original_color == BLACK:
        RB_Delete_Fixup(T, x)


def RB_Delete_Fixup(T, x):
    while x != T.root and x.color == BLACK:
        if x == x.p.left:
            w = x.p.right
            if w.color == RED:
                w.color = BLACK
                x.p.color = RED
                Left_Rotate(T, x.p)
                w = x.p.right
            if w.left.color == BLACK and w.right.color == BLACK:# 9
                w.color = RED
                x = x.p
            else:
                if w.right.color == BLACK:
                    w.left.color = BLACK
                    w.color = RED
                    Right_Rotate(T, w)
                    w = x.p.right
                w.color = x.p.color
                x.p.color = BLACK
                w.right.color = BLACK
                Left_Rotate(T, x.p)
                x = T.root
        else:
            w = x.p.left
            if w.color == RED:
                w.color = BLACK
                x.p.color = RED
                Right_Rotate(T, x.p)
                w = x.p.left
            if w.right.color == BLACK and w.left.color == BLACK:
                w.color = RED
                x = x.p
            else:
                if w.left.color == BLACK:
                    w.right.color = BLACK
                    w.color = RED
                    Left_Rotate(T, w)
                    w = x.p.left
                w.color = x.p.color
                x.p.color = BLACK
                w.left.color = BLACK
                Right_Rotate(T, x.p)
                x = T.root
    x.color = BLACK


# ==========================================
# Словникові операції (з використанням обмежувача T.nil)
# ==========================================
def Inorder_Tree_Walk(T, x):
    if x != T.nil:
        Inorder_Tree_Walk(T, x.left)
        print(f"{x.key}({x.color[0]})", end=" ")
        Inorder_Tree_Walk(T, x.right)


def Tree_Search(T, x, k):
    if x == T.nil or k == x.key:
        return x
    if k < x.key:
        return Tree_Search(T, x.left, k)
    else:
        return Tree_Search(T, x.right, k)


def Iterative_Tree_Search(T, x, k):
    while x != T.nil and k != x.key:
        if k < x.key:
            x = x.left
        else:
            x = x.right
    return x


def Tree_Minimum(T, x):
    while x.left != T.nil:
        x = x.left
    return x


def Tree_Maximum(T, x):
    while x.right != T.nil:
        x = x.right
    return x


def Tree_Successor(T, x):
    if x.right != T.nil:
        return Tree_Minimum(T, x.right)
    y = x.p
    while y != T.nil and x == y.right:
        x = y
        y = y.p
    return y


def Tree_Predecessor(T, x):
    if x.left != T.nil:
        return Tree_Maximum(T, x.left)
    y = x.p
    while y != T.nil and x == y.left:
        x = y
        y = y.p
    return y


# ==========================================
# Демонстрація роботи всіх операцій
# ==========================================
if __name__ == "__main__":
    T = RedBlackTree()
    # Послідовність вставки
    keys = [11, 2, 14, 1, 7, 15, 5, 8, 4]

    for k in keys:
        RB_Insert(T, Node(k))

    print("1. Побудоване ЧЧ-дерево (центрований обхід: ключ(Колір)):")
    Inorder_Tree_Walk(T, T.root)
    print(f"\n   Корінь дерева: {T.root.key} ({T.root.color})\n")

    # Словникові операції: пошук
    target = 7
    found_rec = Tree_Search(T, T.root, target)
    found_iter = Iterative_Tree_Search(T, T.root, target)
    not_found = Iterative_Tree_Search(T, T.root, 99)

    print(f"2. Пошук елемента {target}:")
    print(f"   Tree_Search:          знайдено {found_rec.key} ({found_rec.color})")
    print(f"   Iterative_Tree_Search: знайдено {found_iter.key} ({found_iter.color})")
    print(f"   Пошук неіснуючого 99:  {'T.nil' if not_found == T.nil else not_found.key}\n")

    # Словникові операції: мінімум та максимум
    min_n = Tree_Minimum(T, T.root)
    max_n = Tree_Maximum(T, T.root)
    print(f"3. Мінімум (Tree_Minimum):  {min_n.key} ({min_n.color})")
    print(f"   Максимум (Tree_Maximum): {max_n.key} ({max_n.color})\n")

    # Словникові операції: наступний та попередній
    succ_n = Tree_Successor(T, found_rec)
    pred_n = Tree_Predecessor(T, found_rec)
    print(f"4. Для вузла {found_rec.key}:")
    print(f"   Наступний (Tree_Successor):    {succ_n.key} ({succ_n.color})")
    print(f"   Попередній (Tree_Predecessor): {pred_n.key} ({pred_n.color})\n")

    # Видалення елементів з відновленням балансу (RB_Delete + RB_Delete_Fixup)
    print("5. Видалення вузлів (RB_Delete):")

    # Видалення червоного листка 4 (не потребує RB_Delete_Fixup)
    node_4 = Tree_Search(T, T.root, 4)
    RB_Delete(T, node_4)
    print("   Після видалення 4 (RED):   ", end="")
    Inorder_Tree_Walk(T, T.root)
    print()

    # Видалення чорного вузла 1 (викликає RB_Delete_Fixup)
    node_1 = Tree_Search(T, T.root, 1)
    RB_Delete(T, node_1)
    print("   Після видалення 1 (BLACK): ", end="")
    Inorder_Tree_Walk(T, T.root)
    print()

    # Видалення кореня 7 (вузол з двома дітьми)
    node_7 = Tree_Search(T, T.root, 7)
    RB_Delete(T, node_7)
    print("   Після видалення кореня 7:  ", end="")
    Inorder_Tree_Walk(T, T.root)
    print(f"\n   Новий корінь: {T.root.key} ({T.root.color})")