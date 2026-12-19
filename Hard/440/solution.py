import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    
    MOD = 10**9 + 7
    
    n = int(data[0])
    k = int(data[1])
    
    if n == 1:
        print(1 if k >= 0 else 0)
        return
        
    adj = [[] for _ in range(n + 1)]
    edges = []
    
    idx = 2
    for i in range(n - 1):
        u = int(data[idx])
        v = int(data[idx + 1])
        l = int(data[idx + 2])
        r = int(data[idx + 3])
        idx += 4
        adj[u].append((v, i))
        adj[v].append((u, i))
        edges.append((l, r))
        
    parent = [0] * (n + 1)
    parent_edge = [-1] * (n + 1)
    order = []
    stack = [1]
    parent[1] = -1
    
    while stack:
        u = stack.pop()
        order.append(u)
        for v, e_idx in adj[u]:
            if v != parent[u]:
                parent[v] = u
                parent_edge[v] = e_idx
                stack.append(v)
                
    sz = [1] * (n + 1)
    edge_cnt = [0] * (n - 1)
    
    for u in reversed(order):
        p = parent[u]
        if p != -1:
            sz[p] += sz[u]
            edge_cnt[parent_edge[u]] = sz[u] * (n - sz[u])
            
    min_sum = 0
    for i in range(n - 1):
        min_sum += edge_cnt[i] * edges[i][0]
        
    if min_sum > k:
        print(0)
        return
        
    rem = k - min_sum
    
    dp = [0] * (rem + 1)
    dp[0] = 1
    
    for i in range(n - 1):
        c = edge_cnt[i]
        d = edges[i][1] - edges[i][0]
        if d == 0 or c > rem:
            continue
        
        max_x = d if d < rem // c else rem // c
        limit = (max_x + 1) * c
        
        new_dp = list(dp)
        for j in range(c, rem + 1):
            val = new_dp[j] + new_dp[j - c]
            if val >= MOD:
                val -= MOD
            new_dp[j] = val
            
        for j in range(rem, limit - 1, -1):
            val = new_dp[j] - new_dp[j - limit]
            if val < 0:
                val += MOD
            new_dp[j] = val
            
        dp = new_dp
        
    ans = sum(dp) % MOD
    print(ans)

if __name__ == '__main__':
    solve()
