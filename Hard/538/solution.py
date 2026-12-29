import sys
from collections import deque

def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    n = int(data[0])
    m = int(data[1])
    si = int(data[2])
    sj = int(data[3])
    ti = int(data[4])
    tj = int(data[5])

    if ((si + sj) & 1) != ((ti + tj) & 1):
        sys.stdout.write("-1\r\n")
        return

    if si == ti and sj == tj:
        sys.stdout.write("0\r\n")
        return

    grid = data[6:6 + n]

    cols = m + 1
    total = (n + 1) * cols
    INF = 10**9
    dist = [INF] * total

    start = si * cols + sj
    target = ti * cols + tj
    dist[start] = 0

    dq = deque([start])

    # ASCII codes: '\\' is 92, '/' is 47
    while dq:
        u = dq.popleft()
        d = dist[u]
        if u == target:
            break

        i, j = divmod(u, cols)

        # (i, j) -> (i+1, j+1) using cell (i, j), diagonal '\' (92)
        if i < n and j < m:
            w = 0 if grid[i][j] == 92 else 1
            v = u + cols + 1
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)

        # (i, j) -> (i-1, j-1) using cell (i-1, j-1), diagonal '\' (92)
        if i > 0 and j > 0:
            w = 0 if grid[i - 1][j - 1] == 92 else 1
            v = u - cols - 1
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)

        # (i, j) -> (i-1, j+1) using cell (i-1, j), diagonal '/' (47)
        if i > 0 and j < m:
            w = 0 if grid[i - 1][j] == 47 else 1
            v = u - cols + 1
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)

        # (i, j) -> (i+1, j-1) using cell (i, j-1), diagonal '/' (47)
        if i < n and j > 0:
            w = 0 if grid[i][j - 1] == 47 else 1
            v = u + cols - 1
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)

    ans = dist[target]
    if ans >= INF:
        sys.stdout.write("-1\r\n")
    else:
        sys.stdout.write(f"{ans}\r\n")

if __name__ == "__main__":
    solve()
