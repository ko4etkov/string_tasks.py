import sys


def find_occurrences(s: str, t: str) -> list[int]:
    """Все индексы вхождений T в S. КМП (KMP), O(|S| + |T|)."""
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


def main():
    s = sys.stdin.readline().strip()
    t = sys.stdin.readline().strip()
    print(" ".join(map(str, find_occurrences(s, t))))


if __name__ == "__main__":
    main()
