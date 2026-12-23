import sys, bisect

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])

    # Generate Fibonacci numbers starting with 1,2
    fib = [1, 2]
    while fib[-1] <= 100000:
        fib.append(fib[-1] + fib[-2])
    # fib may contain a value > n, it's fine for binary search

    indices = []
    while n > 0:
        # Find rightmost fib <= n
        idx = bisect.bisect_right(fib, n) - 1
        n -= fib[idx]
        # indices are 1‑based
        indices.append(idx + 1)

    # Already in decreasing order because we always pick the largest possible
    sys.stdout.write(' '.join(map(str, indices)))

if __name__ == "__main__":
    solve()
