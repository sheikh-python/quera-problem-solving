import sys


def sum_digits(x: int) -> int:
    total = 0
    while x > 0:
        total += x % 10
        x //= 10
    return total


def sum_prime_factors(x: int) -> int:
    total = 0
    d = 2
    n = x

    while d * d <= n:
        if n % d == 0:
            total += d
            while n % d == 0:
                n //= d
        d += 1

    if n > 1:
        total += n

    return total


def D(x: int) -> int:
    return x + sum_digits(x) + sum_prime_factors(x)


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    t = data[0]
    queries = data[1:1 + t]

    possible = set()
    for x in range(1, 1001):
        value = D(x)
        if value <= 1000:
            possible.add(value)

    answers = []
    for n in queries:
        answers.append("Yes" if n in possible else "No")

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()
