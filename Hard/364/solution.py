import sys

def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        # read the triangle: row i (1-indexed) has i numbers
        tri = []
        for i in range(1, n + 1):
            row = list(map(int, data[idx:idx + i]))
            idx += i
            tri.append(row)
        # bottom-up dynamic programming
        for i in range(n - 2, -1, -1):
            for j in range(i + 1):
                tri[i][j] += max(tri[i + 1][j], tri[i + 1][j + 1])
        out.append(str(tri[0][0]))
    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()
