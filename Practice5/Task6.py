import hashlib


# ==============================================================================
# 1. СТРУКТУРА ВУЗЛА ТА ПОБУДОВА ДЕРЕВА МЕРКЛА (з файлу buildmtree.py)
# ==============================================================================
class MerkleTreeNode:
    def __init__(self, value):
        self.left = None    # Посилання на лівий дочірній вузол
        self.right = None   # Посилання на правий дочірній вузол
        self.value = value  # Рядкове значення (дані листка або конкатенація хешів дітей)
        # Обчислення SHA-256 хешу для поточного значення вузла (у статті використовувався Keccak)
        self.hashValue = hashlib.sha256(value.encode('utf-8')).hexdigest()


def buildTree(leaves, f):
    """
    Будує дерево Меркла знизу вгору зі списку рядків `leaves`
    та записує структуру кожного рівня у файловий потік `f`.
    """
    nodes = []
    # Крок 1: Створення листових вузлів (Merkle leaves) для кожного вхідного елемента
    for i in leaves:
        nodes.append(MerkleTreeNode(i))

    # Крок 2: Попарне об'єднання вузлів рівень за рівнем, доки не залишиться один корінь
    while len(nodes) != 1:
        temp = []  # Тимчасовий список для вузлів наступного (вищого) рівня
        for i in range(0, len(nodes), 2):
            node1 = nodes[i]
            # Перевіряємо, чи існує правий сусід для утворення пари
            if i + 1 < len(nodes):
                node2 = nodes[i + 1]
            else:
                # Обробка непарної кількості вузлів (як у спрощеному прикладі зі статті):
                # непарний вузол не дублюється (як у Bitcoin), а переноситься на рівень вище
                temp.append(nodes[i])
                break

            # Запис інформації про лівого та правого нащадків у файл
            f.write("Left child : " + node1.value + " | Hash : " + node1.hashValue + " \n")
            f.write("Right child : " + node2.value + " | Hash : " + node2.hashValue + " \n")

            # Конкатенація хешів лівого та правого вузлів і створення батьківської гілки
            concatenatedHash = node1.hashValue + node2.hashValue
            parent = MerkleTreeNode(concatenatedHash)
            parent.left = node1
            parent.right = node2

            f.write(
                "Parent(concatenation of " + node1.value + " and " + node2.value + ") : "
                + parent.value + " | Hash : " + parent.hashValue + " \n"
            )
            temp.append(parent)

        # Переходимо на щойно сформований вищий рівень дерева
        nodes = temp

    # Повертаємо єдиний вузол, що залишився — корінь Меркла (Merkle root)
    return nodes[0]


# ==============================================================================
# 2. ПЕРЕВІРКА ВКЛЮЧЕННЯ ЕЛЕМЕНТА (з файлу checkinclusion.py)
# ==============================================================================
def parseFile(filename="merkle.tree"):
    """
    Зчитує текстове представлення дерева з файлу `merkle.tree` у словник,
    де ключ — значення вузла (або конкатенація хешів), а значення — його хеш.
    """
    f = open(filename, "r")
    tree = {}
    for line in f:
        lineArray = line.split(" ")
        if lineArray[0] == 'Parent(concatenation':
            tree[lineArray[6]] = lineArray[10]
        else:
            tree[lineArray[3]] = lineArray[7]
    f.close()
    return tree


def checkInclusion(inputString, tree):
    """
    Перевіряє наявність `inputString` у дереві та повертає список хешів
    проміжних батьківських вузлів уздовж шляху до кореня.
    """
    op = []
    for key, value in tree.items():
        # Якщо поточний рядок або хеш входить до ключа наступного вузла, піднімаємося вгору
        if inputString in key:
            op.append(value)
            inputString = value
    return op


# ==============================================================================
# 3. ПЕРЕВІРКА УЗГОДЖЕНОСТІ ДВОХ ДЕРЕВ (з файлу checkconsistency.py)
# ==============================================================================
def getHashValue(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def combined(value1, value2):
    return value1 + value2


def checkConsistency(leaves1, leaves2):
    """
    Перевіряє, чи є менший список `leaves1` початковою частиною (префіксом)
    більшого списку `leaves2`, і формує доказ узгодженості (consistency proof).
    """
    # Крок 1: Перевірка того, що всі елементи першого дерева збігаються з початком другого
    i = 0
    while i < len(leaves1):
        if leaves1[i] != leaves2[i]:
            break
        i += 1
    if i < len(leaves1):
        return []  # Дерева неузгоджені (історія була змінена)

    # Крок 2: Побудова обох дерев у файл "merkle.trees" для аналізу їхніх гілок
    f = open("merkle.trees", "w")
    f.write("Merkle Tree 1 \n")
    root1 = buildTree(leaves1, f)
    f.write("\n\n")
    f.write("Merkle Tree 2 \n")
    root2 = buildTree(leaves2, f)
    f.close()

    with open("merkle.trees") as f:
        data = f.readlines()

    # Знаходимо позицію, з якої у файлі починається запис другого дерева
    tree2Index = 0
    for i in range(len(data)):
        if data[i].startswith("Merkle Tree 2"):
            tree2Index = i

    parentLines = [data[i] for i in range(tree2Index, len(data)) if data[i].startswith("Parent(")]
    leftChildLines = [data[i] for i in range(tree2Index, len(data)) if data[i].startswith("Left")]
    rightChildLines = [data[i] for i in range(tree2Index, len(data)) if data[i].startswith("Right")]

    # Перевіряємо, чи входить корінь першого дерева безпосередньо як готовий вузол у друге дерево
    flag = False
    for i in range(len(parentLines)):
        if root1.hashValue in parentLines[i]:
            flag = True
            break

    op = []
    if flag:
        # Випадок А: Перше дерево є повним лівим піддеревом у другому дереві (наприклад, 2 або 4 листки)
        values = []
        combinedHash = ''
        lc = root1.value
        while combinedHash != root2.hashValue:
            for i in range(len(leftChildLines)):
                if lc in leftChildLines[i].split(" ")[-6]:
                    rc = rightChildLines[i].split(" ")[-6]
                    values.append(getHashValue(rc))
                    break
            combinedValue = combined(getHashValue(lc), getHashValue(rc))
            combinedHash = getHashValue(combinedValue)
            lc = combinedValue

        op.append(root1.hashValue)
        op += values
        op.append(root2.hashValue)
    else:
        # Випадок Б: Перше дерево мало непарний правий вузол, який у другому дереві отримав пару
        root1LeftChildValue = data[tree2Index - 5].split(" ")[-6]
        root1RightChildValue = data[tree2Index - 4].split(" ")[-6]
        root1RightChildSiblingValue = leaves2[leaves2.index(root1RightChildValue) + 1]

        values = [
            getHashValue(root1LeftChildValue),
            getHashValue(root1RightChildValue),
            getHashValue(root1RightChildSiblingValue)
        ]
        root1RightChildCombinedValue = combined(
            getHashValue(root1RightChildValue),
            getHashValue(root1RightChildSiblingValue)
        )
        combinedHash = ''
        lc = root1LeftChildValue
        rc = root1RightChildCombinedValue
        while combinedHash != root2.hashValue:
            combinedValue = combined(getHashValue(lc), getHashValue(rc))
            combinedHash = getHashValue(combinedValue)
            lc = combinedValue
            for i in range(len(leftChildLines)):
                if lc in leftChildLines[i].split(" ")[-6]:
                    rc = rightChildLines[i].split(" ")[-6]
                    values.append(getHashValue(rc))
                    break

        op.append(root1.hashValue)
        op += values
        op.append(root2.hashValue)

    return op


# ==============================================================================
# ДЕМОНСТРАЦІЯ РОБОТИ КОДУ
# ==============================================================================
if __name__ == "__main__":
    # 1. Побудова дерева з 5 листків (непарна кількість, як у прикладі з репозиторію та статті)
    leaves = ["alice", "bob", "carol", "david", "eve"]
    with open("merkle.tree", "w") as f:
        root = buildTree(leaves, f)

    print("=== 1. ПОБУДОВА ДЕРЕВА МЕРКЛА (buildmtree.py) ===")
    print(f"Вхідні дані: {leaves}")
    print(f"Merkle Root (SHA-256): {root.hashValue}\n")

    # 2. Перевірка включення елементів (checkinclusion.py)
    print("=== 2. ПЕРЕВІРКА ВКЛЮЧЕННЯ ЕЛЕМЕНТА (checkinclusion.py) ===")
    tree_dict = parseFile("merkle.tree")

    for target in ["bob", "eve", "richard"]:
        proof = checkInclusion(target, tree_dict)
        if len(proof) > 0:
            print(f"Елемент '{target}': YES | Шлях хешів до кореня ({len(proof)} вузл.):")
            for idx, h in enumerate(proof, 1):
                print(f"   Крок {idx}: {h[:16]}...")
        else:
            print(f"Елемент '{target}': NO (відсутній у дереві)")

    # 3. Перевірка узгодженості двох версій дерева (checkconsistency.py)
    print("\n=== 3. ПЕРЕВІРКА УЗГОДЖЕНОСТІ ДЕРЕВ (checkconsistency.py) ===")
    old_leaves = ["alice", "bob", "carol"]
    new_leaves = ["alice", "bob", "carol", "david", "eve"]
    tampered_leaves = ["alice", "MALLORY", "carol", "david", "eve"]

    consistency_ok = checkConsistency(old_leaves, new_leaves)
    print(f"Порівняння {old_leaves} -> {new_leaves}:")
    if len(consistency_ok) > 0:
        print(f"   Результат: YES (доказ містить {len(consistency_ok)} хешів, "
              f"Root1={consistency_ok[0][:12]}..., Root2={consistency_ok[-1][:12]}...)")
    else:
        print("   Результат: NO")

    consistency_fail = checkConsistency(old_leaves, tampered_leaves)
    print(f"Порівняння {old_leaves} -> {tampered_leaves} (підміна даних):")
    print(f"   Результат: {'YES' if len(consistency_fail) > 0 else 'NO (виявлено порушення цілісності!)'}")