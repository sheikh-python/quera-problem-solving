from decimal import Decimal, localcontext
import sys


def myPow(base: Decimal, exp: int) -> Decimal:
    if exp == 0:
        return Decimal(1)
    half = myPow(base, exp >> 1)
    if exp & 1:
        return half * half * base
    return half * half


def main() -> None:
    data = sys.stdin.read().split()
    if len(data) < 2:
        return

    with localcontext() as ctx:
        # 64-bit float (`float`) only has ~15-17 digits of precision, whereas C++
        # `long double` on x86-64 has 80-bit extended precision (~19 digits).
        # Using a high-precision Decimal context prevents rounding drift on large
        # bases/exponents before formatting to 3 decimal places.
        ctx.prec = 60
        base = Decimal(data[0])
        exp = int(data[1])
        result = myPow(base, exp)
        print(f"{result:.3f}")


if __name__ == "__main__":
    main()
