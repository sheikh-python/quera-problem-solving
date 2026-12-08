import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    a = int(data[0])
    x = int(data[1])
    n = int(data[2])
    # The sum is (x + a)^n
    print((a + x) ** n)

if __name__ == "__main__":
    solve()
