import sys


def find_occurrences(s: str, t: str) -> list[int]:
    """Задача 1. Все индексы вхождений T в S. КМП (KMP), O(|S|+|T|)."""
    if not t or len(t) > len(s):
        return []

    # префикс-функция для T
    pi = [0] * len(t)
    k = 0
    for i in range(1, len(t)):
        while k > 0 and t[k] != t[i]:
            k = pi[k - 1]
        if t[k] == t[i]:
            k += 1
        pi[i] = k

    # проход по S
    result = []
    k = 0
    for i, ch in enumerate(s):
        while k > 0 and t[k] != ch:
            k = pi[k - 1]
        if t[k] == ch:
            k += 1
        if k == len(t):
            result.append(i - len(t) + 1)
            k = pi[k - 1]  # продолжаем поиск, не сбрасывая в 0
    return result


def min_cyclic_shift(s: str, t: str) -> int:
    """Задача 2. Минимальный сдвиг вправо, переводящий S в T, или -1. O(n)."""
    if len(s) != len(t) or not s:
        return -1

    doubled = s + s
    n = len(s)

    # ищем первое вхождение T в S+S: его позиция = размер сдвига вправо
    # (сдвиг вправо на k означает: берём последние k символов и ставим вперёд,
    #  т.е. T == S[n-k:] + S[:n-k]; в S+S это вхождение по индексу n-k)
    # минимальное k -> максимальное вхождение среди первых n, но проще:
    # перебираем только позиции 0..n-1 вхождения T в S+S.
    if t not in doubled:
        return -1

    # t in doubled гарантировано; берём минимальный сдвиг = n - (первое вхождение)
    # первое вхождение через find даёт наименьший индекс i, тогда k = n - i,
    # но k должен быть в диапазоне 1..n; если i==0 -> k==n (сдвиг на всю длину = 0,
    # по условию выводим минимальный положительный; здесь i==0 значит T==S -> сдвиг 0).
    i = doubled.find(t)
    if i == 0:
        return 0
    # вхождение может быть только в первых n позициях (длина T == n)
    if i >= n:
        return -1
    return n - i


def main():
    data = sys.stdin.read().splitlines()
    if len(data) < 2:
        return

    # --- Задача 1 ---
    s1, t1 = data[0].strip(), data[1].strip()
    occ = find_occurrences(s1, t1)
    print(" ".join(map(str, occ)))

    # --- Задача 2 ---
    # вход: две строки; если в файле 4 строки — задачи 1 и 2 разделены,
    # иначе используем те же две строки для обеих задач (как в отдельных тестах)
    if len(data) >= 4:
        s2, t2 = data[2].strip(), data[3].strip()
    else:
        s2, t2 = s1, t1
    print(min_cyclic_shift(s2, t2))


if __name__ == "__main__":
    main()