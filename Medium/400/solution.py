import sys
from collections import deque

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])
    grid = input_data[2:2 + n]
    
    total_cells = n * m
    # Every cell has a fixed character, so its phase is uniquely determined:
    # 'E' -> 0, 'Y' -> 1, 'D' -> 2, 'I' -> 3
    # Valid transitions are strictly:
    # 'E' -> 'Y' -> 'D' -> 'I' (earns 1 coin upon reaching 'I') -> 'E' -> ...
    
    char_map = {'E': 0, 'Y': 1, 'D': 2, 'I': 3}
    cell_type = [0] * total_cells
    initial_e = []
    
    for i in range(n):
        row = grid[i]
        base = i * m
        for j in range(m):
            c = row[j]
            t = char_map[c]
            idx = base + j
            cell_type[idx] = t
            if t == 0:
                initial_e.append(idx)
                
    if not initial_e:
        print("Poor Mobin!")
        return

    # Build directed graph on the N*M cells directly
    adj = [[] for _ in range(total_cells)]
    for i in range(n):
        base = i * m
        for j in range(m):
            u = base + j
            target_t = (cell_type[u] + 1) & 3
            if i > 0:
                v = u - m
                if cell_type[v] == target_t:
                    adj[u].append(v)
            if i + 1 < n:
                v = u + m
                if cell_type[v] == target_t:
                    adj[u].append(v)
            if j > 0:
                v = u - 1
                if cell_type[v] == target_t:
                    adj[u].append(v)
            if j + 1 < m:
                v = u + 1
                if cell_type[v] == target_t:
                    adj[u].append(v)

    # BFS from all 'E' cells to find reachable subgraph and compute in-degrees
    visited = bytearray(total_cells)
    in_degree = [0] * total_cells
    queue = deque(initial_e)
    for u in initial_e:
        visited[u] = 1
        
    reachable_count = 0
    while queue:
        u = queue.popleft()
        reachable_count += 1
        for v in adj[u]:
            in_degree[v] += 1
            if not visited[v]:
                visited[v] = 1
                queue.append(v)

    # Kahn's algorithm for topological sort & cycle detection on the reachable subgraph
    topo_queue = deque()
    for u in initial_e:
        if in_degree[u] == 0:
            topo_queue.append(u)
            
    topo_order = []
    while topo_queue:
        u = topo_queue.popleft()
        topo_order.append(u)
        for v in adj[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                topo_queue.append(v)

    # Any cycle reachable from an 'E' must contain E -> Y -> D -> I -> E, yielding infinite coins
    if len(topo_order) < reachable_count:
        print("Poor Uncle!")
        return

    # Longest path DP in topological order:
    # dp[u] = maximum number of 'I' cells (completed "EYDI" sequences) visited ending at u
    dp = [0] * total_cells
    max_coins = 0
    
    for u in topo_order:
        if cell_type[u] == 3:  # Reaching 'I' completes "EYDI" and awards 1 coin immediately
            dp[u] += 1
            if dp[u] > max_coins:
                max_coins = dp[u]
        cur = dp[u]
        for v in adj[u]:
            if cur > dp[v]:
                dp[v] = cur

    if max_coins == 0:
        print("Poor Mobin!")
    else:
        print(max_coins)

if __name__ == "__main__":
    main()
