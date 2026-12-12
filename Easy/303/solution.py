import sys

sys.setrecursionlimit(1000000)


def ShowFibNth(n: int, n_plus_1: int) -> None:
    print(n)
    if n == 1 and n_plus_1 == 1:
        return
    ShowFibNth(n_plus_1 - n, n)


def main() -> None:
    data = sys.stdin.read().split()
    if len(data) < 2:
        return

    a = int(data[0])
    b = int(data[1])
    ShowFibNth(a, b)


if __name__ == "__main__":
    main()
