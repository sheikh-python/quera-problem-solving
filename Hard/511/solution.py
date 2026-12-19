import sys
import heapq


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    adj = [[] for _ in range(n + 1)]
    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        p_raw = int(next(it))
        # Probability that the road is open is q = 1 - p/1000.
        # Roads with p_raw == 1000 (q == 0) are always blocked and can never be traversed.
        if p_raw < 1000:
            q = 1.0 - (p_raw / 1000.0)
            adj[u].append((v, q))
            adj[v].append((u, q))

    # Let E[u] be the minimum expected number of days to reach city n starting from city u.
    # Base case: E[n] = 0.
    # For any city u != n, suppose we consider the set S of neighbors v with E[v] < E[u]
    # ordered by E[v_1] <= E[v_2] <= ... <= E[v_k] < E[u].
    # On a given day, the optimal policy is to move to the available neighbor in S with the smallest E[v],
    # or stay at u if all roads in S are blocked.
    # Thus:
    #   E[u] = 1 + sum_{i=1..k} (prod_{j < i} p_j) * q_i * E[v_i] + (prod_{j <= k} p_j) * E[u]
    # Solving for E[u]:
    #   E[u] = (1 + sum_{i=1..k} (prod_{j < i} p_j) * q_i * E[v_i]) / (1 - prod_{j <= k} p_j)
    #
    # Since E[u] > max_{v in S} E[v], this forms a Dijkstra-like relaxation from destination n backwards:
    # Whenever a node v is finalized with the smallest remaining E[v], it can only improve neighbors u
    # that are not yet finalized (so E[u] > E[v] is guaranteed). As neighbors v of u are finalized in
    # non-decreasing order of E[v], we maintain:
    #   num = 1 + sum_{i} (prod_{j < i} p_j) * q_i * E[v_i]
    #   prod_blocked = prod_{j <= i} p_j
    # Then the candidate value is E_cand = num / (1 - prod_blocked).
    # Adding the next finalized neighbor v_{k+1} improves E[u] if and only if E[v_{k+1}] < E_cand.

    inf = float("inf")
    dist = [inf] * (n + 1)
    dist[n] = 0.0

    num = [1.0] * (n + 1)
    prod_blocked = [1.0] * (n + 1)
    visited = [False] * (n + 1)

    pq = [(0.0, n)]

    while pq:
        d, v = heapq.heappop(pq)
        if visited[v]:
            continue
        visited[v] = True
        if v == 1:
            break

        for u, q in adj[v]:
            if visited[u]:
                continue
            # Only incorporate v if E[v] < current candidate E[u]
            if d < dist[u]:
                pb = prod_blocked[u]
                new_num = num[u] + pb * q * d
                new_pb = pb * (1.0 - q)
                denom = 1.0 - new_pb
                if denom > 0.0:
                    cand = new_num / denom
                    if cand < dist[u]:
                        num[u] = new_num
                        prod_blocked[u] = new_pb
                        dist[u] = cand
                        heapq.heappush(pq, (cand, u))

    sys.stdout.write(f"{dist[1]:.3f}\n")


if __name__ == "__main__":
    solve()
