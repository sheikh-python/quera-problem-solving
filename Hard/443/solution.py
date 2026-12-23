import sys
from collections import deque

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    idx = 0
    n = int(input_data[idx])
    m = int(input_data[idx + 1])
    t = int(input_data[idx + 2])
    k = int(input_data[idx + 3])
    idx += 4

    # Graph representation: adjacency list storing (neighbor, weight)
    adj = [[] for _ in range(n + 1)]
    for _ in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx + 1])
        w = int(input_data[idx + 2])
        idx += 3
        # Edges with weight >= k can never be part of a path of length < k
        if w < k:
            adj[u].append((v, w))
            adj[v].append((u, w))

    # Minimum distance from any active creditor to each city
    # We only care about distances strictly less than k.
    # Initialize with k (meaning >= k, i.e., safe).
    dist = [k] * (n + 1)
    safe_count = n

    # Since edge weights w are integers in [1, 100] and k <= 100,
    # we can use Dial's algorithm (bucket queue) with k buckets (0 to k-1).
    buckets = [deque() for _ in range(k)]

    out = []
    for _ in range(t):
        a = int(input_data[idx])
        idx += 1

        # Add new creditor at city a (distance 0)
        if dist[a] > 0:
            if dist[a] == k:
                safe_count -= 1
            dist[a] = 0
            buckets[0].append(a)

            # Propagate shortest paths up to k - 1 using bucket queue
            for d in range(k):
                q = buckets[d]
                while q:
                    u = q.popleft()
                    # If a shorter path to u was already found, skip stale entry
                    if d > dist[u]:
                        continue
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            if dist[v] == k:
                                safe_count -= 1
                            dist[v] = nd
                            buckets[nd].append(v)

        out.append(str(safe_count))

    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()
