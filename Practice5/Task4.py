null = None


class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = null
        self.is_key = False

    def hasChild(self, char):
        return char in self.children

    def addChild(self, char):
        self.children[char] = TrieNode()

    def getChild(self, char):
        return self.children[char]

    def setValue(self, value):
        self.value = value

    def setKey(self, flag):
        self.is_key = flag

    def isKey(self):
        return self.is_key

    def getDescendants(self):
        descendants = [self]
        for char in self.children:
            child = self.children[char]
            descendants.extend(child.getDescendants())
        return descendants


class Trie:
    def __init__(self):
        self.root = TrieNode()


# ==========================================
# Algorithm 1: Вставка вузла в префіксне дерево
# ==========================================
def insert(trie, key, value):
    node = trie.root
    for i in range(0, len(key)):          
        char = key[i]
        if not node.hasChild(char):
            node.addChild(char)
        node = node.getChild(char)
    node.setValue(value)
    node.setKey(True)


# ==========================================
# Algorithm 2: Пошук вузла в префіксному дереві
# ==========================================
def lookup(trie, key):
    node = trie.root
    for i in range(0, len(key)):
        char = key[i]
        if not node.hasChild(char):
            return null
        node = node.getChild(char)
    if node.isKey():
        return node
    else:
        return null


# ==========================================
# Algorithm 3: Пошук усіх ключів за заданим префіксом
# ==========================================
def prefixSearch(trie, prefix):
    results = []
    if len(prefix) == 0:
        return results
    node = trie.root
    for i in range(0, len(prefix)):
        char = prefix[i]
        if not node.hasChild(char):
            return null
        node = node.getChild(char)
    for d in node.getDescendants():
        if d.isKey():
            results.append(d)
    return results


# ==========================================
# Завантаження слів із файлу WordList та автодоповнення
# ==========================================
def build_trie_from_file(filename):
    trie = Trie()
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                word = line.strip()
                if word:
                    insert(trie, word, word)
        print(f"Дерево успішно побудовано з файлу '{filename}'.")
    except FileNotFoundError:
        print(f"Файл '{filename}' не знайдено. Використано тестовий набір слів.")
        sample_words = [
            "le", "leet", "code", "coding", "coder",
            "to", "tea", "ted", "ten", "in", "inn",
            "tree", "trie", "try", "train", "track"
        ]
        for word in sample_words:
            insert(trie, word, word)
    return trie


# ==========================================
# Демонстрація роботи всіх операцій
# ==========================================
if __name__ == "__main__":
    # Побудова дерева з файлу WordList.txt (або тестового словника, якщо файл відсутній)
    trie = build_trie_from_file("WordList.txt")

    # Демонстрація Algorithm 2 (lookup)
    print("\n1. Перевірка точного пошуку (lookup):")
    for test_word in ["leet", "le", "lee", "unknown"]:
        found_node = lookup(trie, test_word)
        if found_node != null:
            print(f"   Слово '{test_word}' знайдено (value = '{found_node.value}')")
        else:
            print(f"   Слово '{test_word}' відсутнє (null)")

    # Демонстрація Algorithm 3 (prefixSearch) — система автодоповнення
    print("\n2. Автодоповнення за префіксом (prefixSearch):")
    user_prefix = input("Введіть префікс для автодоповнення (наприклад, 'le', 'tr' або 'co'): ").strip()
    matched_nodes = prefixSearch(trie, user_prefix)

    if matched_nodes == null or len(matched_nodes) == 0:
        print(f"   Слів із префіксом '{user_prefix}' не знайдено.")
    else:
        suggestions = [n.value for n in matched_nodes]
        print(f"   Знайдені варіанти автодоповнення для '{user_prefix}': {suggestions}")