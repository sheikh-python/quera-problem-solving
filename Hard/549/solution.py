import heapq
import sys


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    n = int(data[0])
    m = int(data[1])

    if n == 1:
        print(0)
        return

    # p_i < i holds for all 2 <= i <= n.
    # For each node i >= 2, we need to cover the tree edge (i, p_i).
    # A party (u, v, c) with v ancestor of u covers all edges on path(u, v).
    # Bottom-up greedy on tree depths (since p_i < i, processing i from n down to 2 is valid):
    # At node u (if edge (u, p_u) is still uncovered), we MUST pick some party (x, v, c)
    # where x is in subtree(u) and v is a proper ancestor of u (depth[v] < depth[u]).
    # Picking such a party covers all edges from x up to v, including (u, p_u) and everything
    # above u up to v. Any future edge that needs covering will be strictly higher than v
    # (or in another branch), so the optimal choice at u is simply the minimum-cost valid party.
    # When we pick a party with cost c covering up to v, we can subtract c from all other
    # candidate parties in u's heap (lazy offset) and merge u's heap into p_u's heap
    # (small-to-large merging), filtering out parties whose top v has depth[v] >= depth[p_u]
    # (or rather, when popped at node k, we check depth[v] < depth[k]).

    parent = [0] * (n + 1)
    depth = [0] * (n + 1)
    idx = 2
    for i in range(2, n + 1):
        p = int(data[idx])
        idx += 1
        parent[i] = p
        depth[i] = depth[p] + 1

    # Store parties starting at u: (cost, depth[v])
    parties = [[] for _ in range(n + 1)]
    for _ in range(m):
        u = int(data[idx])
        v = int(data[idx + 1])
        c = int(data[idx + 2])
        idx += 3
        parties[u].append((c, depth[v]))

    # For each node, maintain a min-heap of (adjusted_cost, depth_v) and a lazy offset
    heaps = [[] for _ in range(n + 1)]
    offset = [0] * (n + 1)

    total_cost = 0

    for u in range(n, 1, -1):
        h = heaps[u]
        off = offset[u]

        for c, dv in parties[u]:
            heapq.heappush(h, (c - off, dv))

        # Find minimum cost party covering edge (u, parent[u]), i.e., dv < depth[u]
        du = depth[u]
        while h and h[0][1] >= du:
            heapq.heappop(h)

        # Problem guarantees a valid cover always exists
        best_adj, best_dv = h[0]
        best_cost = best_adj + off
        total_cost += best_cost

        # All remaining parties in h cover up to best_dv for free (already paid best_cost),
        # so their additional cost if chosen later is reduced by best_cost.
        off -= best_cost
        offset[u] = off

        # Merge u's heap into parent[u]'s heap using small-to-large
        p = parent[u]
        if p > 1:
            hp = heaps[p]
            off_p = offset[p]
            if len(h) > len(hp):
                # Swap so h is smaller
                heaps[p] = h
                offset[p] = off
                h, hp = hp, h
                off, off_p = off_p, off

            dp = depth[p]
            delta = off - off_p
            for adj_c, dv in h:
                if dv < dp:
                    heapq.heappush(hp, (adj_c + delta, dv))
            # Clear u's heap to save memory
            heaps[u] = []

    print(total_cost)


if __name__ == "__main__":
    solve()
