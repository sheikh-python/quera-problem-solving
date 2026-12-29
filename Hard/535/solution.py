import sys
from collections import deque

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    idx = 0
    n = int(data[idx]); idx += 1
    m = int(data[idx]); idx += 1
    k = int(data[idx]); idx += 1
    
    # Map each free cell to a compact integer ID in [0, num_free - 1]
    grid_id = [[-1] * m for _ in range(n)]
    obstacles = set()
    for _ in range(k):
        r = int(data[idx]) - 1; idx += 1
        c = int(data[idx]) - 1; idx += 1
        obstacles.add((r, c))
        
    free_cells = []
    for r in range(n):
        for c in range(m):
            if (r, c) not in obstacles:
                grid_id[r][c] = len(free_cells)
                free_cells.append((r, c))
                
    V = len(free_cells)
    
    # Precompute transitions for each of the 4 directions: Up, Down, Left, Right
    # We need reverse edges for backwards BFS from diagonal states (u, u)
    # 0: Up, 1: Down, 2: Left, 3: Right
    rev_adj = [[[] for _ in range(V)] for _ in range(4)]
    
    # Up & Down (column by column)
    for c in range(m):
        # Up: top to bottom
        stop_u = -1
        for r in range(n):
            u = grid_id[r][c]
            if u == -1:
                stop_u = -1
            else:
                if stop_u == -1:
                    stop_u = u
                rev_adj[0][stop_u].append(u)
                
        # Down: bottom to top
        stop_d = -1
        for r in range(n - 1, -1, -1):
            u = grid_id[r][c]
            if u == -1:
                stop_d = -1
            else:
                if stop_d == -1:
                    stop_d = u
                rev_adj[1][stop_d].append(u)
                
    # Left & Right (row by row)
    for r in range(n):
        # Left: left to right
        stop_l = -1
        for c in range(m):
            u = grid_id[r][c]
            if u == -1:
                stop_l = -1
            else:
                if stop_l == -1:
                    stop_l = u
                rev_adj[2][stop_l].append(u)
                
        # Right: right to left
        stop_r = -1
        for c in range(m - 1, -1, -1):
            u = grid_id[r][c]
            if u == -1:
                stop_r = -1
            else:
                if stop_r == -1:
                    stop_r = u
                rev_adj[3][stop_r].append(u)

    # Notice: If two robots meet at cell x after move d, x MUST be a stopping cell in direction d!
    # Therefore, we only ever need to start BFS from (x, x) where x has non-empty rev_adj[d][x],
    # and in general, any state reached after >= 1 move is a pair of stopping cells (x, y) for the same direction d.
    # To keep memory tiny and speed high in Python, we store distances only for pairs (x, y) where x <= y,
    # and we only queue states (x, y) that can actually be stopping positions!
    
    # Even simpler and faster:
    # A pair (u, v) with u != v transitions in 1 step to (nxt[d][u], nxt[d][v]).
    # Notice that nxt[d][u] and nxt[d][v] are both stopping cells in direction d!
    # Let S_d be the set of stopping cells in direction d.
    # For each row/col, there are at most (obstacles in row/col + 1) stopping cells.
    # Total stopping cells across the whole grid in direction d is at most k + n (or k + m) <= 800!
    # Wait: 800 * 800 = 640,000 pairs!
    # Let's verify this!
    # In any single slide in direction d, EVERY cell lands on a stopping cell of direction d!
    # Why? Because a slide stops ONLY at the grid boundary or immediately before an obstacle.
    # There are at most n (or m) boundary stops + at most k obstacle stops <= 400 + 400 = 800 stopping cells per direction!
    # Thus, after the VERY FIRST move (in direction d), both robots MUST be at stopping cells of direction d!
    # So the state space of reachable pairs after >= 1 move has size at most 4 * 800 * 800 / 2 ~ 1.28 * 10^6!
    
    # Let's build the forward transition table nxt[d][u] and identify stopping cells.
    nxt = [[0] * V for _ in range(4)]
    stop_cells = [[] for _ in range(4)]
    is_stop = [[False] * V for _ in range(4)]
    
    for d in range(4):
        for stop_u in range(V):
            if rev_adj[d][stop_u]:
                stop_cells[d].append(stop_u)
                is_stop[d][stop_u] = True
                for u in rev_adj[d][stop_u]:
                    nxt[d][u] = stop_u

    # Map each stopping cell in direction d to a local index [0, len(stop_cells[d]) - 1]
    stop_idx = [[-1] * V for _ in range(4)]
    for d in range(4):
        for i, u in enumerate(stop_cells[d]):
            stop_idx[d][u] = i

    # Distance array for pairs of stopping cells within each direction d:
    # dist_d[d][i * cnt + j] stores min moves to merge from (stop_cells[d][i], stop_cells[d][j])
    # initialized to -1 (or 255/65535 using bytearray / array)
    # Max possible distance between two states in a 400x400 grid is well below 65535 (actually < 2000).
    from array import array
    INF = 65535
    dist_d = []
    queue = deque()
    
    for d in range(4):
        cnt = len(stop_cells[d])
        arr = array('H', [INF]) * (cnt * cnt)
        # Diagonal states (u, u) have distance 0
        for i in range(cnt):
            arr[i * cnt + i] = 0
            queue.append((d, i, i))
        dist_d.append(arr)
        
    # Multi-source BFS over (d, i, j) where state is (u = stop_cells[d][i], v = stop_cells[d][j])
    # When we step backwards with move d_prev:
    # A pair (u_prev, v_prev) transitions under d_prev to (u, v) iff:
    # nxt[d_prev][u_prev] == u AND nxt[d_prev][v_prev] == v.
    # For (u_prev, v_prev) to itself be a state in our graph, u_prev and v_prev must be stopping cells
    # for some direction d_state!
    # Wait: if (u_prev, v_prev) is NOT a stopping-cell pair for any direction, it can ONLY be the initial query state!
    # And for the initial query state (u0, v0), we simply try all 4 first moves d0 in {0, 1, 2, 3}:
    # after 1 move, it becomes (nxt[d0][u0], nxt[d0][v0]), which IS a stopping-cell pair in direction d0!
    # Therefore, inside the BFS, we ONLY need transitions between stopping-cell pairs!
    
    # Pre-filter rev_adj: for each d_prev and stop_u, group u_prev by which directions d_state have is_stop[d_state][u_prev] == True
    # Actually, a cell u_prev can be a stopping cell for multiple directions (up to 4).
    # Even better: store for each cell u a bitmask of directions for which u is a stopping cell!
    stop_mask = [0] * V
    for d in range(4):
        for u in stop_cells[d]:
            stop_mask[u] |= (1 << d)
            
    # Precompute for each d_prev and each u in stop_cells[d_prev], the list of predecessors u_prev that have stop_mask[u_prev] != 0
    useful_rev = [[[] for _ in range(V)] for _ in range(4)]
    for d_prev in range(4):
        for u in stop_cells[d_prev]:
            useful_rev[d_prev][u] = [u_prev for u_prev in rev_adj[d_prev][u] if stop_mask[u_prev]]

    # Run BFS
    # Note: To save half the work and memory, enforce i <= j in (d, i, j)
    while queue:
        d, i, j = queue.popleft()
        cnt = len(stop_cells[d])
        cur_dist = dist_d[d][i * cnt + j]
        nd = cur_dist + 1
        u = stop_cells[d][i]
        v = stop_cells[d][j]
        
        for d_prev in range(4):
            pu_list = useful_rev[d_prev][u]
            if not pu_list:
                continue
            pv_list = useful_rev[d_prev][v]
            if not pv_list:
                continue
                
            for u_prev in pu_list:
                mu = stop_mask[u_prev]
                for v_prev in pv_list:
                    common_mask = mu & stop_mask[v_prev]
                    if not common_mask:
                        continue
                    # For every direction d_s where both u_prev and v_prev are stopping cells
                    # Update dist_d[d_s] if unvisited
                    temp_mask = common_mask
                    while temp_mask:
                        lsb = temp_mask & -temp_mask
                        d_s = lsb.bit_length() - 1
                        temp_mask ^= lsb
                        
                        si = stop_idx[d_s][u_prev]
                        sj = stop_idx[d_s][v_prev]
                        if si > sj:
                            si, sj = sj, si
                        cnt_s = len(stop_cells[d_s])
                        pos = si * cnt_s + sj
                        if dist_d[d_s][pos] == INF:
                            dist_d[d_s][pos] = nd
                            queue.append((d_s, si, sj))

    # Answer queries
    q = int(data[idx]); idx += 1
    out = []
    for _ in range(q):
        r1 = int(data[idx]) - 1; idx += 1
        c1 = int(data[idx]) - 1; idx += 1
        r2 = int(data[idx]) - 1; idx += 1
        c2 = int(data[idx]) - 1; idx += 1
        
        u = grid_id[r1][c1]
        v = grid_id[r2][c2]
        
        if u == v:
            out.append("0")
            continue
            
        ans = INF
        for d in range(4):
            nu = nxt[d][u]
            nv = nxt[d][v]
            if nu == nv:
                ans = 1
                break
            si = stop_idx[d][nu]
            sj = stop_idx[d][nv]
            if si > sj:
                si, sj = sj, si
            cnt = len(stop_cells[d])
            d_val = dist_d[d][si * cnt + sj]
            if d_val + 1 < ans:
                ans = d_val + 1
                
        if ans >= INF:
            out.append("-1")
        else:
            out.append(str(ans))
            
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == '__main__':
    solve()
