import sys, heapq

def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)

    # Read four cost matrices
    # Each matrix has n*m integers
    r = [[0]*m for _ in range(n)]
    d = [[0]*m for _ in range(n)]
    l = [[0]*m for _ in range(n)]
    u = [[0]*m for _ in range(n)]

    for i in range(n):
        for j in range(m):
            r[i][j] = next(it)
    for i in range(n):
        for j in range(m):
            d[i][j] = next(it)
    for i in range(n):
        for j in range(m):
            l[i][j] = next(it)
    for i in range(n):
        for j in range(m):
            u[i][j] = next(it)

    base_cost = 0
    minCost = [[0]*m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            mc = r[i][j]
            if d[i][j] < mc: mc = d[i][j]
            if l[i][j] < mc: mc = l[i][j]
            if u[i][j] < mc: mc = u[i][j]
            minCost[i][j] = mc
            base_cost += mc

    INF = 10**18
    dist = [INF]*(n*m)
    start = 0  # (0,0)
    target = n*m - 1  # (n-1,m-1)
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        dcur, idx = heapq.heappop(pq)
        if dcur != dist[idx]:
            continue
        if idx == target:
            break
        i = idx // m
        j = idx % m
        cur_min = minCost[i][j]

        # Right
        if j + 1 < m:
            w = r[i][j] - cur_min
            ni = i * m + (j + 1)
            nd = dcur + w
            if nd < dist[ni]:
                dist[ni] = nd
                heapq.heappush(pq, (nd, ni))
        # Down
        if i + 1 < n:
            w = d[i][j] - cur_min
            ni = (i + 1) * m + j
            nd = dcur + w
            if nd < dist[ni]:
                dist[ni] = nd
                heapq.heappush(pq, (nd, ni))
        # Left
        if j - 1 >= 0:
            w = l[i][j] - cur_min
            ni = i * m + (j - 1)
            nd = dcur + w
            if nd < dist[ni]:
                dist[ni] = nd
                heapq.heappush(pq, (nd, ni))
        # Up
        if i - 1 >= 0:
            w = u[i][j] - cur_min
            ni = (i - 1) * m + j
            nd = dcur + w
            if nd < dist[ni]:
                dist[ni] = nd
                heapq.heappush(pq, (nd, ni))

    answer = base_cost + dist[target]
    print(answer)

if __name__ == "__main__":
    solve()
