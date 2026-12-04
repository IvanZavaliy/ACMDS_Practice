NIL = None


class Node:
    def __init__(self, char=None, freq=0):
        self.char = char
        self.freq = freq
        self.left = NIL
        self.right = NIL


# ==========================================
# Операції черги з пріоритетами Q
# ==========================================
def Extract_Min(Q):
    min_index = 0
    for i in range(1, len(Q)):
        if Q[i].freq < Q[min_index].freq:
            min_index = i
    return Q.pop(min_index)


def Insert(Q, z):
    Q.append(z)


# ==========================================
# Побудова дерева Хаффмана
# ==========================================
def Huffman(C):
    n = len(C)
    Q = list(C)
    for i in range(1, n):
        z = Node()
        x = Extract_Min(Q)
        z.left = x
        y = Extract_Min(Q)
        z.right = y
        z.freq = x.freq + y.freq
        Insert(Q, z)
    return Extract_Min(Q)


# ==========================================
# Крок 1: Підрахунок частот (ймовірностей) символів
# ==========================================
def Build_Frequency_Set(text):
    frequencies = {}
    for ch in text:
        if ch in frequencies:
            frequencies[ch] += 1
        else:
            frequencies[ch] = 1

    C = []
    for ch, freq in frequencies.items():
        C.append(Node(char=ch, freq=freq))
    return C


# ==========================================
# Крок 3: Присвоєння кодів символам (0 - ліворуч, 1 - праворуч)
# ==========================================
def Generate_Codes(node, current_code, codes):
    if node == NIL:
        return

    # Якщо досягли листка (вузол містить символ)
    if node.char is not None:
        # Обробка випадку, коли в тексті лише один унікальний символ
        codes[node.char] = current_code if current_code != "" else "0"
        return

    Generate_Codes(node.left, current_code + "0", codes)
    Generate_Codes(node.right, current_code + "1", codes)


# ==========================================
# Стиснення тексту та розрахунок коефіцієнта
# ==========================================
def Huffman_Compress(text):
    C = Build_Frequency_Set(text)
    root = Huffman(C)

    codes = {}
    Generate_Codes(root, "", codes)

    compressed_text = ""
    for ch in text:
        compressed_text += codes[ch]

    original_bits = len(text) * 8
    compressed_bits = len(compressed_text)
    compression_ratio = compressed_bits / original_bits

    return compressed_text, codes, original_bits, compressed_bits, compression_ratio


# ==========================================
# Демонстрація роботи
# ==========================================
if __name__ == "__main__":
    data = "AAAAAAABCCCCCCDDEEEEE"
    compressed, code_table, orig_size, comp_size, ratio = Huffman_Compress(data)

    print(f"Початковий текст: {data}")
    print(f"Довжина початкового тексту: {len(data)} символів ({orig_size} біт)\n")

    print("Таблиця кодів Хаффмана:")
    for symbol, code in sorted(code_table.items()):
        print(f"   '{symbol}': {code}")

    print(f"\nСтиснений текст (бітова послідовність):\n{compressed}")
    print(f"\nРозмір стисненого тексту: {comp_size} біт")
    print(f"Коефіцієнт стиснення (стиснений / початковий): {ratio:.4f} ({ratio * 100:.2f}%)")