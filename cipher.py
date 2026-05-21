def clean_text(text):
    return "".join(ch.upper() for ch in text if ch.isalpha())


def expand_key(text, keyword):
    result, j = "", 0
    for _ in text:
        result += keyword[j]
        j = (j + 1) % len(keyword)
    return result


def first_layer_encrypt(text, keytext):
    result = ""
    for i, ch in enumerate(text):
        p = ord(ch) - ord("A")
        k = ord(keytext[i]) - ord("A")
        result += chr((p + k + i) % 26 + ord("A"))
    return result


def first_layer_decrypt(text, keytext):
    result = ""
    for i, ch in enumerate(text):
        c = ord(ch) - ord("A")
        k = ord(keytext[i]) - ord("A")
        result += chr((c - k - i + 260) % 26 + ord("A"))
    return result


def make_grid(text, cols):
    while len(text) % cols != 0:
        text += "X"
    rows = len(text) // cols
    return [[text[r * cols + c] for c in range(cols)] for r in range(rows)]


def get_wave_order(rows, cols):
    order = []
    for col in range(cols):
        rng = range(rows) if col % 2 == 0 else range(rows - 1, -1, -1)
        for row in rng:
            order.append((row, col))
    return order


def read_wave(grid):
    rows, cols = len(grid), len(grid[0])
    result = ""
    for col in range(cols):
        rng = range(rows) if col % 2 == 0 else range(rows - 1, -1, -1)
        for row in rng:
            result += grid[row][col]
    return result


def fill_wave(ciphertext, rows, cols):
    grid = [["" for _ in range(cols)] for _ in range(rows)]
    idx = 0
    for col in range(cols):
        rng = range(rows) if col % 2 == 0 else range(rows - 1, -1, -1)
        for row in rng:
            grid[row][col] = ciphertext[idx]
            idx += 1
    return grid


def read_normal(grid):
    return "".join(ch for row in grid for ch in row)


def encrypt(text, keyword):
    text = clean_text(text)
    keyword = clean_text(keyword)
    if not text:
        raise ValueError("Text cannot be empty")
    if not keyword:
        raise ValueError("Keyword cannot be empty")

    keytext = expand_key(text, keyword)
    first = first_layer_encrypt(text, keytext)
    cols = len(keyword)
    grid = make_grid(first, cols)
    rows = len(grid)
    ciphertext = read_wave(grid)

    return {
        "ciphertext": ciphertext,
        "original_length": len(text),
        "steps": {
            "clean_text": text,
            "keyword": keyword,
            "expanded_key": keytext,
            "first_layer": first,
            "grid": [list(row) for row in grid],
            "rows": rows,
            "cols": cols,
            "wave_order": get_wave_order(rows, cols),
        },
    }


def decrypt(ciphertext, keyword, original_length):
    ciphertext = clean_text(ciphertext)
    keyword = clean_text(keyword)
    if not ciphertext:
        raise ValueError("Ciphertext cannot be empty")
    if not keyword:
        raise ValueError("Keyword cannot be empty")

    cols = len(keyword)
    if len(ciphertext) % cols != 0:
        raise ValueError(
            f"Ciphertext length ({len(ciphertext)}) must be divisible by keyword length ({cols})"
        )

    rows = len(ciphertext) // cols
    grid = fill_wave(ciphertext, rows, cols)
    first = read_normal(grid)
    trimmed = first[:original_length]
    keytext = expand_key(trimmed, keyword)
    plaintext = first_layer_decrypt(trimmed, keytext)

    return {
        "plaintext": plaintext,
        "steps": {
            "ciphertext": ciphertext,
            "keyword": keyword,
            "grid": [list(row) for row in grid],
            "rows": rows,
            "cols": cols,
            "wave_order": get_wave_order(rows, cols),
            "after_wave": first,
            "trimmed": trimmed,
            "expanded_key": keytext,
        },
    }
