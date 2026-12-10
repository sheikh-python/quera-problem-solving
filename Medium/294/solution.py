import math
import sys


def format_num(val: float) -> str:
    # Avoid negative zero "-0.000"
    if abs(val) < 1e-11:
        val = 0.0
    return f"{val:.3f}"


def solve() -> None:
    data = sys.stdin.read().split()
    if len(data) < 3:
        return

    a = float(data[0])
    b = float(data[1])
    c = float(data[2])

    eps = 1e-11

    # Case 1: a == 0 (Linear or degenerate equation: bx + c = 0)
    if abs(a) < eps:
        if abs(b) < eps:
            # Since a, b, c are not all zero simultaneously, c != 0 -> no solution
            sys.stdout.write("IMPOSSIBLE\r\n")
        else:
            x = -c / b
            sys.stdout.write(f"{format_num(x)}\r\n")
        return

    # Case 2: a != 0 (Quadratic equation: ax^2 + bx + c = 0)
    delta = b * b - 4.0 * a * c

    if delta < -eps:
        sys.stdout.write("IMPOSSIBLE\r\n")
    elif abs(delta) <= eps:
        x = -b / (2.0 * a)
        sys.stdout.write(f"{format_num(x)}\r\n")
    else:
        sqrt_delta = math.sqrt(delta)
        x1 = (-b - sqrt_delta) / (2.0 * a)
        x2 = (-b + sqrt_delta) / (2.0 * a)
        if x1 > x2:
            x1, x2 = x2, x1
        sys.stdout.write(f"{format_num(x1)}\r\n{format_num(x2)}\r\n")


if __name__ == "__main__":
    solve()
