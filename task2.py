import sys


def min_cyclic_shift(s: str, t: str) -> int:
    """Минимальный сдвиг вправо, переводящий S в T, или -1. O(n)."""
    if len(s) != len(t) or not s:
        return -1
    n = len(s)
    if s == t:
        return 0
    # T — циклический сдвиг S <=> T — подстрока S+S.
    # Сдвиг вправо на k: T == S[n-k:] + S[:n-k], это вхождение T в S+S
    # по индексу n-k. Минимальному k соответствует ПОСЛЕДНЕЕ вхождение.
    i = (s + s).rfind(t)
    return n - i if i != -1 else -1


def main():
    s = sys.stdin.readline().strip()
    t = sys.stdin.readline().strip()
    print(min_cyclic_shift(s, t))


if __name__ == "__main__":
    main()
