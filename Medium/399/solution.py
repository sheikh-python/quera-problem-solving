import sys
from collections import deque

def solve() -> None:
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    idx = 0
    start_digits = data[idx:idx + 5]
    idx += 5
    target_digits = data[idx:idx + 5]
    idx += 5
    n = data[idx]
    idx += 1

    def encode(digs):
        v = 0
        for d in digs:
            v = v * 10 + d
        return v

    start = encode(start_digits)
    target = encode(target_digits)

    MAX_STATE = 100000  # 10^5
    forbidden = [False] * MAX_STATE
    for _ in range(n):
        forb_digits = data[idx:idx + 5]
        idx += 5
        forbidden[encode(forb_digits)] = True

    # If start or target is forbidden, impossible
    if forbidden[start] or forbidden[target]:
        print(-1)
        return

    if start == target:
        print(0)
        return

    pow10 = [10000, 1000, 100, 10, 1]  # position weights from leftmost to rightmost

    dist = [-1] * MAX_STATE
    q = deque()
    dist[start] = 0
    q.append(start)

    while q:
        cur = q.popleft()
        cur_dist = dist[cur]
        for pos in range(5):
            digit = (cur // pow10[pos]) % 10

            # rotate clockwise (+1)
            nd = (digit + 1) % 10
            nxt = cur + (nd - digit) * pow10[pos]
            if not forbidden[nxt] and dist[nxt] == -1:
                dist[nxt] = cur_dist + 1
                if nxt == target:
                    print(dist[nxt])
                    return
                q.append(nxt)

            # rotate counter‑clockwise (-1)
            nd = (digit + 9) % 10  # same as (digit - 1) mod 10
            nxt = cur + (nd - digit) * pow10[pos]
            if not forbidden[nxt] and dist[nxt] == -1:
                dist[nxt] = cur_dist + 1
                if nxt == target:
                    print(dist[nxt])
                    return
                q.append(nxt)

    print(-1)


if __name__ == "__main__":
    solve()
