import timeit

# Читання текстів

with open("text_1.txt", encoding="cp1251") as f:
    text1 = f.read()

with open("text_2.txt", encoding="utf-8-sig") as f:
    text2 = f.read()


# Алгоритм Кнута-Морріса-Пратта


def kmp_search(text, pattern):
    """Пошук підрядка алгоритмом Кнута-Морріса-Пратта."""
    n, m = len(text), len(pattern)
    if m == 0:
        return 0

    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    i = j = 0
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == m:
            return i - j
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


# Алгоритм Боєра-Мура


def bm_search(text, pattern):
    """Пошук підрядка алгоритмом Боєра-Мура (таблиця поганого символу)."""
    n, m = len(text), len(pattern)
    if m == 0:
        return 0

    bad_char = {}
    for i in range(m):
        bad_char[pattern[i]] = i

    shift = 0
    while shift <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1
        if j < 0:
            return shift
        else:
            bc = bad_char.get(text[shift + j], -1)
            shift += max(1, j - bc)
    return -1


# Алгоритм Рабіна-Карпа


def rk_search(text, pattern):
    """Пошук підрядка алгоритмом Рабіна-Карпа."""
    n, m = len(text), len(pattern)
    if m == 0:
        return 0

    BASE = 256
    MOD = 101

    pattern_hash = 0
    window_hash = 0
    h = 1

    for _ in range(m - 1):
        h = (h * BASE) % MOD

    for i in range(m):
        pattern_hash = (BASE * pattern_hash + ord(pattern[i])) % MOD
        window_hash = (BASE * window_hash + ord(text[i])) % MOD

    for i in range(n - m + 1):
        if pattern_hash == window_hash:
            if text[i : i + m] == pattern:
                return i
        if i < n - m:
            window_hash = (
                BASE * (window_hash - ord(text[i]) * h) + ord(text[i + m])
            ) % MOD
            if window_hash < 0:
                window_hash += MOD
    return -1


# Benchmark


def measure(func, text, pattern, repeats=100):
    """Повертає середній час у мілісекундах."""
    t = timeit.Timer(lambda: func(text, pattern))
    total = t.timeit(number=repeats)
    return (total / repeats) * 1000


def run_benchmark(text, text_name, existing, fake):
    print(f"\n{'='*60}")
    print(f"  {text_name}  (довжина: {len(text)} символів)")
    print(f"{'='*60}")

    algorithms = {
        "KMP": kmp_search,
        "Boyer-Moore": bm_search,
        "Rabin-Karp": rk_search,
    }

    for label, pattern in [("існуючий", existing), ("вигаданий", fake)]:
        found = any(f(text, pattern) != -1 for f in algorithms.values())
        print(f"\n  Підрядок ({label}): «{pattern}»  (знайдено: {found})")
        print(f"  {'-'*50}")
        results = {}
        for name, func in algorithms.items():
            ms = measure(func, text, pattern)
            results[name] = ms
            print(f"  {name:<14} {ms:.4f} мс")
        fastest = min(results, key=results.get)
        print(f"  → Найшвидший: {fastest}")


# Підрядки для статті 1
existing1 = "алгоритмів"
fake1 = "квантовий нейромережевий процесор"

# Підрядки для статті 2
existing2 = "рекомендаційної системи"
fake2 = "блокчейн децентралізованої платформи"

run_benchmark(
    text1, "Стаття 1: Алгоритми у бібліотеках мов програмування", existing1, fake1
)
run_benchmark(
    text2, "Стаття 2: Методи та структури даних для бази даних", existing2, fake2
)
