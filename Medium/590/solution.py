import sys
import math

def main():
    data = sys.stdin.read().split()
    if len(data) < 2:
        return
    n, m = int(data[0]), int(data[1])
    g = math.gcd(n, m)
    l = (n // g) * m
    print(g, l)

if __name__ == "__main__":
    main()
