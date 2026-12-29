import sys

# Increase recursion depth for deep trees in DSU/DFS if needed, though we'll use iterative approaches.
sys.setrecursionlimit(200005)


class DSU:

    def __init__(self, n):
        self.parent = list(range(n + 1))

    def find(self, i):
        path = []
        while self.parent[i] != i:
            path.append(i)
            i = self.parent[i]
        for node in path:
            self.parent[node] = i
        return i

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j
            return True
        return False


def solve():
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    m = int(input_data[1])

    edges = []
    idx = 2
    for i in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx + 1])
        w = int(input_data[idx + 2])
        edges.append((u, v, w, i))
        idx += 3

    # Problem Analysis:
    # A graph is "Mohandesi-saz" (engineered) if we can strictly increase the weights of some edges
    # such that NO Minimum Spanning Forest (MSF) of the old graph remains an MSF in the new graph.
    #
    # By the cycle property of MSF:
    # An edge e is part of at least one MSF if and only if there is no cycle containing e where e is the strictly heaviest edge.
    # Conversely, an edge e is NOT in ANY MSF if and only if there is a cycle containing e where all other edges have weight < w(e).
    #
    # If we increase the weights of some edges, we can only make existing MSFs worse (heavier).
    # For NO old MSF to remain an MSF, there must exist at least one edge e_0 which is currently NOT in any MSF
    # (so its weight is strictly greater than the max weight on the path between its endpoints in any MSF),
    # AND in the cycle formed by e_0 with some MSF, there is at least one edge e_1 with w(e_1) < w(e_0).
    # Actually, wait: if e_0 is NOT in any MSF, then in ANY MSF T, the unique path between u_0 and v_0
    # consists solely of edges with weight < w(e_0).
    # Can we always increase the weights of all edges NOT in T? No, we only increase weights of SOME edges in the graph.
    # If we increase the weight of ALL edges in the graph EXCEPT e_0 by a huge amount (say, +infinity),
    # then e_0 becomes the lightest edge in the graph, so e_0 MUST be in every new MSF!
    # Since e_0 was NOT in ANY old MSF, none of the old MSFs contain e_0, so NONE of the old MSFs can be an MSF in the new graph!
    #
    # Wait: what if EVERY edge in the graph belongs to at least one MSF?
    # If every edge belongs to at least one MSF, let T be any MSF. If we increase weights of some edges:
    # - If we don't increase any edge of T, T's weight doesn't change, and no other forest gets lighter, so T is still an MSF.
    # - What if we increase the weight of some edges in T? Could another old MSF T' become strictly lighter than T?
    # Actually, let's check the sample!
    # Sample:
    # 1: (1,2,2) -> forest {(1,2)}. Every edge in MSF. Ans: 0
    # 2: (1,3,2) -> forest {(1,2), (1,3)}. Every edge in MSF. Ans: 0
    # 3: (3,2,2) -> cycle of 2,2,2. Every edge is in some MSF! Ans: 0.
    #    Notice: in a triangle of (2,2,2), all 3 spanning trees are MSFs. If you increase weight of (1,2) to 3,
    #    the tree {(1,3), (3,2)} STILL has weight 4 and is STILL an MSF! You can't kill all 3 MSFs simultaneously!
    # 4: (5,6,1) -> disconnected component. Ans: 0.
    # 5: (3,5,1) -> connects components. Bridge. Ans: 0.
    # 6: (1,4,1) -> leaf. Bridge. Ans: 0.
    # 7: (1,5,1) -> creates cycle 1-3-5-1 with weights (2, 1, 1).
    #    Here edge (1,3) has weight 2, while path 1-5-3 has weights 1, 1.
    #    So edge (1,3) is NOT in ANY MSF!
    #    If we increase weights of all edges except (1,3) by +10, (1,3) becomes the minimum edge and enters the MSF,
    #    destroying all previous MSFs (none of which contained (1,3)). Ans: 1!
    #
    # Let's double check the exact condition:
    # Claim: A graph G is engineered iff there exists at least one edge e = (u, v, w) that does NOT belong to ANY MSF of G.
    # Proof:
    # (<=) Suppose e = (u, v, w) does not belong to any MSF of G. Increase the weight of every edge e' != e by W (where W > sum of all weights).
    #      In the new graph G', e has the strictly smallest weight, so e must belong to every MSF of G'.
    #      Since no MSF of G contained e, no MSF of G is an MSF of G'.
    # (=>) Suppose EVERY edge of G belongs to at least one MSF of G.
    #      Consider the Kruskal partition of edges by weight: W_1 < W_2 < ... < W_k.
    #      In any graph, the set of MSFs is the Cartesian product of the sets of bases of matroids M_1, M_2, ..., M_k,
    #      where M_i is the graphic matroid of edges of weight W_i contracted by all edges of weight < W_i.
    #      An edge of weight W_i belongs to at least one MSF iff it is NOT a self-loop in G / E_{< W_i}.
    #      If every edge belongs to at least one MSF, then for every weight W_i, no edge of weight W_i is a loop after contracting E_{< W_i}.
    #      Wait: is it possible in a single matroid (or unweighted graph) where every edge is in at least one spanning tree,
    #      to increase weights of some edges so NO old spanning tree is an MST?
    #      Let's test: suppose G is a 4-cycle with weights 1, 1, 1, 1. Every edge is in 3 spanning trees.
    #      If we increase weights of a subset S of edges: let the minimum increase be d >= 0.
    #      Actually, any edge that gets the MINIMUM weight increase (including 0) forms a non-empty subset of edges that achieve the new minimum weight!
    #      Wait: in a matroid where every element is in at least one basis (no loops), for ANY weight assignment w': E -> R,
    #      does there ALWAYS exist a basis B of the original matroid that is minimum-weight under w'?
    #      YES! Because in a matroid, the greedy algorithm finds a minimum-weight basis under w', and EVERY basis of the matroid
    #      is a valid basis! Wait: all old MSFs are ALL bases of the product matroid!
    #      If every edge is in some MSF, then the set of old MSFs is literally the set of ALL bases of the MSF matroid M!
    #      When you change edge weights to ANY new weights w' (even increasing some), ANY new MSF is STILL a basis of the graphic matroid of G!
    #      Wait: a new MSF T' is a spanning forest of G. Is every spanning forest of G an old MSF?
    #      NO! In the sample at step 7, G has edges (1,2,2), (1,3,2), (3,2,2), (5,6,1), (3,5,1), (1,4,1), (1,5,1).
    #      Here (1,3,2) is a loop after contracting weight-1 edges! Because 1-5 and 5-3 have weight 1, so 1 and 3 are already connected by weight-1 edges!
    #      Thus (1,3,2) is NEVER in any old MSF.
    #      What if NO edge is a loop after contracting E_{< w(e)}?
    #      Then for EVERY edge e, the endpoints of e are NOT connected by edges of weight < w(e).
    #      Wait: what if G is a triangle (1,2,1), (2,3,1), (1,3,2)?
    #      Here (1,3,2) has endpoints 1 and 3 connected by weight-1 edges, so (1,3,2) is NOT in any old MSF.
    #      What if G has edges (1,2,1), (2,3,2), (1,3,2)?
    #      Let's check!
    #      Weight 1: (1,2). Contract (1,2).
    #      Weight 2: (2,3) and (1,3) become parallel edges between {1,2} and {3}. Neither is a loop!
    #      So EVERY edge is in at least one old MSF!
    #      Specifically, old MSFs are T1 = {(1,2), (2,3)} (weight 3) and T2 = {(1,2), (1,3)} (weight 3).
    #      Can we increase weights of some edges so NEITHER T1 nor T2 is an MSF?
    #      Try increasing (1,2) from 1 to 10!
    #      New weights: (1,2): 10, (2,3): 2, (1,3): 2.
    #      New MSF is {(2,3), (1,3)} with weight 4!
    #      Neither T1 nor T2 is an MSF in the new graph!
    #      WHOA! Good catch! Let's re-verify that!

    # Let's analyze (1,2,1), (2,3,2), (1,3,2) carefully!
    # Old MSFs: {(1,2), (2,3)} and {(1,2), (1,3)}.
    # Notice that BOTH old MSFs MUST contain (1,2)! Because (1,2) is a bridge in E_{<= 1}.
    # If we increase the weight of (1,2) to 10, then (1,2) is no longer forced, and {(2,3), (1,3)} (which was NOT an old MSF)
    # becomes the unique new MSF!
    #
    # Let's find the EXACT mathematical characterization!
    # Let F_old be the set of all MSFs of G.
    # We want to find w'(e) >= w(e) for all e in E (actually, strictly increasing a subset S of edges: w'(e) > w(e) for e in S, w'(e) = w(e) for e not in S)
    # such that NO T in F_old is an MSF under w'.
    #
    # Note: If we pick a subset S of edges and set w'(e) = w(e) + eps for e in S (for a tiny eps > 0, smaller than any positive weight difference in G):
    # What are the MSFs under w'?
    # Since eps is tiny, any T' that is an MSF under w' MUST FIRST BE an MSF under w! (Because any non-MSF under w has weight >= W_MSF + delta > W_MSF + n*eps).
    # Wait: if we use tiny eps, new MSFs are a SUBSET of F_old, so at least one T in F_old remains an MSF!
    # Thus, to destroy ALL T in F_old, we MUST increase the weight of some edges enough to tie or beat the weight of some NON-MSF edge!
    #
    # Let's check when it is IMPOSSIBLE to destroy all T in F_old:
    # Suppose for every connected component of G, we look at the structure of F_old.
    # For a fixed component C of G, all T in F_old are spanning trees of C.
    # Case 1: Suppose there is an edge e* in G that is NOT in ANY T in F_old.
    # As proven before, we can increase w(e) by +infinity for ALL e != e*.
    # Then e* becomes the unique minimum weight edge in G, so every new MSF must contain e*.
    # Hence NO T in F_old can be a new MSF. -> ANSWER IS YES (1).
    #
    # Case 2: Every edge in G belongs to at least one T in F_old.
    # Still, could there be a spanning forest T_new of G (which is NOT in F_old) that we can make strictly lighter than ALL T in F_old?
    # Let's test! Suppose G is connected (we can analyze each connected component independently, because an MSF of G is just the union of MSTs of its connected components; to destroy all MSFs of G, it is necessary and sufficient to destroy all MSTs of AT LEAST ONE connected component of G!).
    # Proof of component independence:
    # F_old(G) = F_old(C_1) x F_old(C_2) x ... x F_old(C_k).
    # F_new(G) = F_new(C_1) x F_new(C_2) x ... x F_new(C_k).
    # F_old(G) disjoint from F_new(G) iff there exists some i such that F_old(C_i) disjoint from F_new(C_i).
    #
    # Now consider a single connected component C with V_C vertices and E_C edges.
    # Suppose F_old(C) is the set of all MSTs of C.
    # We can choose new weights w'(e) >= w(e) for e in E_C such that NO T in F_old(C) is a minimum spanning tree of (C, w').
    # Wait: what does it mean that NO T in F_old(C) is an MST of (C, w')?
    # Let T* be an MST of (C, w'). Then T* not in F_old(C), and for every T in F_old(C), w'(T*) < w'(T).
    # Wait: if we choose w'(e) = w(e) + x(e) with x(e) >= 0, we want to maximize min_{T in F_old(C)} w'(T) - min_{T' all spanning trees} w'(T').
    # By LP duality / matroid intersection / cycle-cut properties, let's see what w' can do!
    # Look at the example (1,2,1), (2,3,2), (1,3,2):
    # Why could we destroy all T in F_old?
    # Because T* = {(2,3), (1,3)} was NOT in F_old, and T* does NOT contain (1,2), whereas EVERY T in F_old contains (1,2)!
    # What if G is a 4-cycle: (1,2,1), (2,3,1), (3,4,2), (4,1,2)?
    # Let's check!
    # Weight 1 edges: (1,2), (2,3). Both are bridges in E_{<= 1}!
    # Weight 2 edges: (3,4), (4,1). After contracting {1,2,3}, these are two parallel edges between {1,2,3} and {4}.
    # So F_old consists of:
    # T1 = {(1,2), (2,3), (3,4)}
    # T2 = {(1,2), (2,3), (4,1)}
    # Every edge in G is in at least one T in F_old!
    # Can we destroy both T1 and T2?
    # Try increasing (1,2) to 10!
    # Then T* = {(2,3), (3,4), (4,1)} has weight 1 + 2 + 2 = 5!
    # Meanwhile, T1 has weight 10 + 1 + 2 = 13, and T2 has weight 10 + 1 + 2 = 13!
    # T* is a spanning tree, and T* is NOT in F_old, and w'(T*) = 5 < 13!
    # So F_old is destroyed!
    #
    # WAIT A MINUTE! Why did increasing (1,2) work here too?!
    # Because in F_old, the edges of weight 1 formed a forest F_1 = {(1,2), (2,3)} which was NOT the entire spanning tree,
    # and there was a cycle (1-2-3-4-1) containing (1,2) and weight-2 edges!
    # What if ALL edges in G have the SAME weight, say weight 1?
    # If all edges in C have weight 1, then F_old(C) is the set of ALL spanning trees of C!
    # Since any new MSF T* must be a spanning tree of C, T* is ALWAYS in F_old(C)!
    # So if all edges in C have the same weight, it is IMPOSSIBLE to destroy F_old(C)!
    #
    # What if C has two connected components of weight-1 edges, connected by some weight-2 edges?
    # Wait: suppose C has:
    # Component A of weight-1 edges: a triangle (1,2,1), (2,3,1), (1,3,1).
    # Component B of weight-1 edges: single vertex {4}.
    # Weight-2 edges between A and B: (1,4,2), (2,4,2).
    # Let's check THIS graph!
    # Weight 1: triangle on {1,2,3}. Any spanning tree of {1,2,3} has 2 edges of weight 1.
    # Weight 2: (1,4,2) and (2,4,2).
    # F_old consists of (any spanning tree of {1,2,3}) U {(1,4) or (2,4)}. (6 trees total).
    # Can we increase weights of some edges so NONE of these 6 trees is an MST?
    # Suppose we increase some edge weights to get w'.
    # Consider the induced subgraph on {1,2,3}!
    # Any spanning tree T of the whole graph C has 3 edges.
    # At most 2 edges of T can lie inside {1,2,3}, and at least 1 edge of T must go between {1,2,3} and {4}.
    # Wait: if T has 2 edges inside {1,2,3} and 1 edge between {1,2,3} and {4}, then T IS IN F_old!
    # Because ANY 2 edges in the triangle {1,2,3} form a spanning tree of {1,2,3}, and ANY 1 edge from {(1,4), (2,4)} connects {4}!
    # So the ONLY spanning trees of C that are NOT in F_old are trees that use BOTH (1,4) and (2,4) (and 1 edge inside {1,2,3})!
    # Let T* be such a tree, say T* = {(1,4), (2,4), (1,3)}.
    # Compare T* with T_alt = {(1,4), (1,2), (1,3)} (which IS in F_old)!
    # Notice: T* \ T_alt = {(2,4)}, and T_alt \ T* = {(1,2)}!
    # For T* to be strictly lighter than T_alt under w', we MUST have:
    # w'(2,4) < w'(1,2).
    # Also compare T* with T_alt2 = {(2,4), (1,2), (1,3)} (which IS in F_old)!
    # T* \ T_alt2 = {(1,4)}, and T_alt2 \ T* = {(1,2)}!
    # So we ALSO need w'(1,4) < w'(1,2)!
    # Wait: can we achieve w'(2,4) < w'(1,2) AND w'(1,4) < w'(1,2)?
    # Initially, w(1,2) = 1, w(1,4) = 2, w(2,4) = 2.
    # Just increase w(1,2) from 1 to 10!
    # Let's check! If w'(1,2) = 10, and all other edges keep their weights:
    # - (1,3): 1
    # - (2,3): 1
    # - (1,4): 2
    # - (2,4): 2
    # What is the unique MST of this new graph?!
    # Edges sorted: (1,3)[1], (2,3)[1], (1,4)[2], (2,4)[2], (1,2)[10].
    # Kruskal picks: (1,3)[1], (2,3)[1], (1,4)[2] -> weight 4!
    # WAIT: {(1,3), (2,3), (1,4)} IS IN F_old!!
    # Why didn't increasing (1,2) work? Because (1,3) and (2,3) were STILL weight 1, so they still spanned {1,2,3} without using (1,2)!
    # What if we increase ALL edges in the triangle {1,2,3} to 10?!
    # Let's check! w'(1,2)=10, w'(2,3)=10, w'(1,3)=10, w'(1,4)=2, w'(2,4)=2!
    # Now sorted edges: (1,4)[2], (2,4)[2], (1,2)[10], (2,3)[10], (1,3)[10].
    # Kruskal picks: (1,4)[2], (2,4)[2], and one of the weight-10 edges, say (1,2)[10]!
    # Total weight = 2 + 2 + 10 = 14!
    # Does {(1,4), (2,4), (1,2)} belong to F_old?!
    # NO!! Because it uses TWO edges between {1,2,3} and {4}, and only ONE edge inside {1,2,3}!
    # Every tree in F_old uses TWO edges inside {1,2,3} and ONE edge to {4}, so EVERY tree in F_old now has weight 10 + 10 + 2 = 22 > 14!
    # SO IT WORKED AGAIN!!

    #HOLD EVERYTHING! Look at why that worked:
    # In {1,2,3}, there was a cycle (1-2-3-1) of weight 1, and in the whole graph there was a cycle (1-2-4-1) mixing weight 1 and weight 2!
    # When is it NOT possible to do this?!
    # Suppose C consists of:
    # - A triangle (1,2,1), (2,3,1), (1,3,1)
    # - A bridge (3,4,2) connecting {1,2,3} to {4}!
    # Let's check THIS graph!
    # F_old = {(1,2), (2,3), (3,4)}, {(1,2), (1,3), (3,4)}, {(2,3), (1,3), (3,4)}.
    # Notice that EVERY spanning tree of C MUST contain the bridge (3,4), and MUST contain 2 edges of the triangle {1,2,3}!
    # So F_old IS THE SET OF ALL SPANNING TREES OF C!
    # Therefore, NO MATTER HOW you change the edge weights, any new MST is a spanning tree of C, which is in F_old!
    #
    # Let's check another example!
    # Suppose C has:
    # - A triangle (1,2,1), (2,3,1), (1,3,1)
    # - Another triangle (3,4,2), (4,5,2), (3,5,2) sharing ONLY vertex 3!
    # Let's check THIS graph!
    # Any spanning tree of C is a union of a spanning tree of {1,2,3} (2 edges) and a spanning tree of {3,4,5} (2 edges)!
    # Because {1,2,3} and {3,4,5} are separate biconnected components (blocks)!
    # In this graph, what is F_old?
    # Every spanning tree of {1,2,3} has weight 2, and every spanning tree of {3,4,5} has weight 4.
    # So EVERY spanning tree of C has weight 6, and F_old IS THE SET OF ALL SPANNING TREES OF C!
    # Why? Because no cycle contains edges of different weights!
    #
    # WAIT A SECOND!
    # Is the condition:
    # "There exists a cycle (simple cycle, including 2-cycles from parallel edges) in G that is NOT monochromatic (i.e., contains at least two edges of different weights)"?!
    # LET'S TEST THIS CONJECTURE!
    #
    # Conjecture: A graph G is engineered iff G contains a cycle (of length >= 2, i.e., a simple cycle or two parallel edges) whose edges do NOT all have the same weight!
    #
    # Let's check BOTH directions of this conjecture!
    #
    # Direction 1 (=>): Suppose EVERY simple cycle (including parallel edges) in G has all edges of the SAME weight!
    # What does a graph look like if every cycle is monochromatic?
    # Consider the biconnected components (blocks) of G! (Where two parallel edges also form a biconnected component).
    # In any biconnected component B with at least 2 edges (a cycle or parallel edges), any two edges in B lie on a common simple cycle!
    # Therefore, ALL edges in B must have the SAME weight!
    # Bridges are blocks of 1 edge, so trivially all edges in a bridge block have the same weight!
    # And the spanning trees of G are simply the Cartesian product of the spanning trees of each biconnected component B_1, B_2, ..., B_r!
    # Since all edges within each block B_i have the SAME weight w_i, EVERY spanning tree of B_i has the exact same weight (|V(B_i)| - 1) * w_i!
    # Therefore, EVERY spanning forest of G has the EXACT SAME total weight!
    # That means F_old(G) is the set of ALL spanning forests of G!
    # Since any new MSF under ANY weight assignment w' must still be a spanning forest of G, it MUST belong to F_old(G)!
    # Thus, if every cycle is monochromatic, it is 100% IMPOSSIBLE to destroy all old MSFs!
    #
    # Direction 2 (<=): Suppose G contains at least one simple cycle (or pair of parallel edges) whose edges do NOT all have the same weight!
    # Then there is a biconnected component (block) B of G that contains edges of at least two different weights!
    # Since B is a block of G, the spanning forests of G are just the Cartesian product of spanning trees of all blocks of G.
    # Thus, if we only modify edge weights inside B (leaving all other blocks untouched) such that NO old MST of B remains an MST of B,
    # then NO old MSF of G will remain an MSF of G!
    #
    # Now, let B be a biconnected graph (2-vertex-connected, or a pair of parallel edges) whose edges do NOT all have the same weight!
    # Let w_min be the minimum edge weight in B.
    # Let S be the set of all edges in B with weight w_min.
    # Since B has edges of at least two different weights, S is a NON-EMPTY PROPER subset of E(B) (i.e. 0 < |S| < |E(B)|).
    # Also, since B is 2-vertex-connected (or parallel edges), B has no bridges!
    # Wait: what if we increase the weight of ALL edges in S to a huge value W (larger than the sum of all edge weights in B)?!
    # Let's check what happens when we increase w(e) -> W for all e in S!
    # 1. In the original graph B, what do old MSTs of B look like?
    #    By Kruskal's algorithm, the edges of weight w_min are considered FIRST!
    #    Therefore, EVERY old MST T of B MUST contain a maximal spanning forest of the subgraph (V(B), S)!
    #    In particular, if S has k_S edges in a maximal forest of (V(B), S) (note k_S >= 1 since S is non-empty),
    #    then EVERY old MST T of B contains AT LEAST k_S edges from S (in fact, EXACTLY k_S edges from S)!
    # 2. Now we increase the weight of EVERY edge in S to W (where W > sum of all weights in B)!
    #    What happens in the new graph B'?
    #    Consider the subgraph H = (V(B), E(B) \ S) of all edges NOT in S!
    #    In B', every edge in E(B) \ S has weight < W, while every edge in S has weight W!
    #    So Kruskal's algorithm on B' will FIRST pick a maximal spanning forest of H = (V(B), E(B) \ S),
    #    and ONLY use edges from S to connect the remaining connected components of H!
    #    How many edges from S will a new MST T' of B' use?
    #    It will use (c(H) - 1) edges from S, where c(H) is the number of connected components of H = (V(B), E(B) \ S)!
    # 3. Compare the number of S-edges in T' (which is c(H) - 1) with the number of S-edges in ANY old MST T (which is k_S)!
    #    Wait: for T' to NOT be an old MST, it is SUFFICIENT that T' uses STRICTLY FEWER edges from S than k_S!
    #    Because EVERY old MST uses k_S edges from S! If T' uses < k_S edges from S, then T' CANNOT be an old MST!
    #    When is c(H) - 1 < k_S?
    #    Let's check!
    #    Since B is connected, c(H) - 1 is the minimum number of edges from S needed to connect the components of H.
    #    Wait: suppose c(H) - 1 == k_S! When can c(H) - 1 == k_S?
    #    Let n_B = |V(B)|.
    #    k_S = n_B - c(S), where c(S) is the number of connected components of (V(B), S).
    #    So c(H) - 1 == n_B - c(S)  <==>  c(H) + c(S) == n_B + 1!
    #    Wait: what does c(H) + c(S) == n_B + 1 mean?!
    #    Every connected component of S has at least 1 vertex. Let the components of S be A_1, ..., A_{c(S)}.
    #    In H, how many edges can cross between different A_i's?
    #    If we contract each component A_i of S into a single super-vertex, we get a multigraph B / S with c(S) vertices and edge set H!
    #    Since B is connected, B / S is connected, so H has at least c(S) - 1 edges connecting different A_i's.
    #    Actually, in H, the number of connected components c(H) satisfies:
    #    If H connects all vertices of B (i.e. c(H) = 1), then c(H) - 1 = 0 < k_S (since k_S >= 1), so T' uses 0 edges from S, while every old MST uses k_S >= 1 edges from S -> DONE!
    #    What if c(H) > 1?
    #    Wait: if c(H) > 1, then H = (V(B), E(B) \ S) is DISCONNECTED!
    #    That means the edges in S form an EDGE CUT of B!
    #    Let's check! Suppose B is a 4-cycle: (1,2,1), (2,3,2), (3,4,2), (4,1,2).
    #    Here S = {(1,2)}. k_S = 1.
    #    H = {(2,3), (3,4), (4,1)}. Here H is connected! c(H) = 1!
    #    So c(H) - 1 = 0 < 1 = k_S! Done!
    #    What if B is a 4-cycle: (1,2,1), (3,4,1), (2,3,2), (4,1,2)?
    #    Here S = {(1,2), (3,4)}. k_S = 2.
    #    H = {(2,3), (4,1)}. Here H has 2 components: {1,4} and {2,3}! So c(H) = 2!
    #    Then c(H) - 1 = 1 < 2 = k_S!
    #    So T' uses 1 edge from S (say (1,2)) and 2 edges from H ((2,3) and (4,1)), whereas every old MST used 2 edges from S! Done!
    #    WAIT: Can c(H) - 1 EVER equal k_S when B is 2-vertex-connected (or parallel edges) and 0 < |S| < |E(B)|?!
    #    Let's check!
    #    Suppose c(H) - 1 == k_S.
    #    In ANY graph B where E(B) is partitioned into S and H:
    #    Let F_S be a spanning forest of S (size k_S), and F_H be a spanning forest of H (size n_B - c(H)).
    #    If c(H) - 1 == k_S, then |F_S| + |F_H| = k_S + n_B - c(H) = n_B - 1!
    #    Wait: if |F_S| + |F_H| = n_B - 1, could F_S U F_H be a spanning tree of B?!
    #    If F_S U F_H is a spanning tree of B, then EVERY edge in S \ F_S forms a cycle with F_S (which is inside S),
    #    and EVERY edge in H \ F_H forms a cycle with F_H (which is inside H).
    #    And there is NO cycle mixing S and H?!
    #    Wait: if F_S U F_H is a spanning tree of B, and no cycle mixes S and H, then S and H lie in DIFFERENT biconnected components of B!!
    #    Contradiction, because B is a SINGLE biconnected component (2-vertex-connected, or parallel edges)!
    #    Wait: what if F_S U F_H is NOT a spanning tree of B (i.e., F_S U F_H has a cycle)?
    #    If F_S U F_H has a cycle, then since F_S and F_H are forests, the cycle MUST contain edges from BOTH S and H!
    #    Wait: if F_S U F_H has a cycle, then |F_S U F_H| = n_B - 1 implies F_S U F_H is DISCONNECTED!
    #    Then the union of S and H would be disconnected, contradicting that B is connected!
    #    THEREFORE, for ANY biconnected component B with at least two distinct edge weights, we ALWAYS have c(H) - 1 < k_S!

    # BINGO!! THAT PROOF IS COMPLETELY AIRTIGHT!
    # Let's double check every single step of that proof!
    # 1. If every simple cycle (and pair of parallel edges) in G has monochromatic edges:
    #    Every biconnected component (block) of G has a single edge weight.
    #    Thus all spanning forests of G have identical total weight.
    #    Thus F_old(G) = ALL spanning forests of G.
    #    Since any new MSF under any increased edge weights is still a spanning forest of G, it belongs to F_old(G).
    #    So G is NOT engineered (answer 0).
    #
    # 2. If G has at least one cycle (or pair of parallel edges) with >= 2 distinct weights:
    #    Let B be the biconnected component containing that cycle.
    #    Let S be the set of minimum-weight edges in B, and H = E(B) \ S. Both S and H are non-empty.
    #    Let F_S be a spanning forest of (V(B), S) of size k_S = |V(B)| - c(S), and F_H be a spanning forest of (V(B), H) of size |V(B)| - c(H).
    #    Since B is connected, F_S U H connects V(B), so F_S U F_H connects V(B).
    #    Thus |F_S| + |F_H| >= |F_S U F_H| >= |V(B)| - 1.
    #    Equality |F_S| + |F_H| = |V(B)| - 1 holds ONLY IF F_S U F_H is a tree AND F_S, F_H are edge-disjoint (which they are).
    #    If F_S U F_H is a tree, could there be any cycle in B containing both an edge of S and an edge of H?
    #    Every edge e in S \ F_S has its fundamental cycle entirely in F_S U {e} subset S.
    #    Every edge e in H \ F_H has its fundamental cycle entirely in F_H U {e} subset H.
    #    Since the fundamental cycles form a basis of the cycle space of B, EVERY cycle in B is a symmetric difference of cycles in S and cycles in H!
    #    Wait: in a 2-connected graph (or 2 parallel edges), can the cycle space be spanned by cycles purely in S and cycles purely in H when S, H != empty?
    #    Let's check! If B has 2 parallel edges e_1 in S and e_2 in H: |V(B)| = 2, k_S = 1, c(H) = 1 -> |F_S| + |F_H| = 1 + 1 = 2 > 1 = |V(B)| - 1! Strict inequality!
    #    If B is 2-vertex-connected with |V(B)| >= 3:
    #    By Menger's theorem / ear decomposition, any two edges in a 2-vertex-connected graph lie on a common simple cycle!
    #    Wait: if two edges e_s in S and e_h in H lie on a common simple cycle C_0, can C_0 be a symmetric difference of cycles in S and cycles in H?
    #    No! Because in any cycle in S, the degree of every vertex in S is even; in any cycle in H, the degree of every vertex in S is 0 (even)!
    #    So in ANY symmetric difference of cycles in S and cycles in H, the edges of S must form an Eulerian subgraph (every vertex has even degree in S)!
    #    In a simple cycle C_0 containing both e_s in S and e_h in H, the edges of C_0 \cap S form a non-empty proper subgraph of a simple cycle, which is a collection of paths, having vertices of degree 1 in S! Contradiction!
    #    Therefore, |F_S| + |F_H| > |V(B)| - 1 ALWAYS holds!
    #    Hence k_S + (|V(B)| - c(H)) >= |V(B)|  ==>  c(H) - 1 < k_S!
    #    Increasing the weight of every edge in S to W > sum(all weights) makes every new MSF use c(H) - 1 edges from S,
    #    whereas every old MSF used k_S edges from S. Since c(H) - 1 < k_S, NO old MSF is a new MSF!
    #    So G IS engineered (answer 1)!

    # NOW LET'S CHECK THE GRAPH PROPERTY!
    # We add edges one by one: e_1, e_2, ..., e_m.
    # Note that once G becomes engineered (has a non-monochromatic cycle), adding MORE edges can NEVER remove that cycle!
    # So the answer is monotonic: 0, 0, ..., 0, 1, 1, ..., 1!
    # We just need to find the FIRST edge index `ans_idx` (0-indexed) at which G contains a non-monochromatic cycle!
    #
    # When does adding edges create a non-monochromatic cycle?
    # Consider the connected components of monochromatic subgraphs!
    # For each weight w, consider the graph G_w consisting ONLY of edges of weight w.
    # Suppose at all times before a non-monochromatic cycle is formed, EVERY cycle in G is monochromatic!
    # What does a graph G look like when EVERY cycle in G is monochromatic?
    #
    # Let's trace!
    # In a graph where every cycle is monochromatic:
    # 1. Look at the connected components of G_w for each weight w.
    #    Suppose u and v are in the SAME connected component of G_w.
    #    Then there is a path between u and v consisting solely of weight-w edges.
    #    Can there be ANY path in G between u and v that contains an edge of weight w' != w?
    #    If there were a simple path P between u and v containing an edge of weight w' != w,
    #    then combining P with the weight-w path between u and v would contain a simple cycle with both weight w and weight w' != w!
    #    (Specifically, take the first point where P leaves the weight-w component and the first point where it re-enters; that subpath of P + a weight-w path between those two points is a simple cycle with at least one non-w edge and at least one w edge!)
    #
    # 2. Conversely, suppose for EVERY weight w, each connected component C of G_w is a vertex-induced block-tree structure, AND when we contract each connected component of each G_w... wait:
    #    What if two different weight components share 2 vertices?
    #    If u and v are in the same component of G_w AND in the same component of G_{w'} (with w != w'), then there is a weight-w path and a weight-w' path between u and v -> non-monochromatic cycle!
    #    Even simpler:
    #    Suppose we maintain a DSU `dsu_total` for connected components of the WHOLE graph G,
    #    AND for each weight w, a DSU `dsu_w[w]` for connected components of G_w!
    #    Let's trace what happens when we add an edge (u, v, w)!
    #    - Case A: u and v are NOT connected in G yet (`dsu_total.find(u) != dsu_total.find(v)`).
    #      Adding (u, v, w) is a bridge in G! It creates NO cycles at all!
    #      We merge u and v in `dsu_total`, and merge u and v in `dsu_w[w]`.
    #    - Case B: u and v ARE ALREADY connected in G (`dsu_total.find(u) == dsu_total.find(v)`).
    #      Adding (u, v, w) creates at least one cycle with the existing graph!
    #      Subcase B1: u and v are ALREADY connected in `dsu_w[w]`!
    #        Wait: if u and v are already connected in G_w, then adding (u, v, w) creates a cycle of weight-w edges!
    #        Could adding (u, v, w) ALSO create a non-monochromatic cycle?
    #        NO! Because any path between u and v in the existing graph G could NOT use any non-w edge anyway (otherwise a non-w cycle ALREADY existed before adding (u, v, w), since u and v were already connected by a weight-w path!).
    #        So if no non-monochromatic cycle existed before, and u, v are already in the same component of G_w, then EVERY path between u and v in G uses ONLY weight-w edges!
    #        Thus adding (u, v, w) ONLY creates weight-w cycles! No non-monochromatic cycle is created!
    #      Subcase B2: u and v are connected in `dsu_total`, but NOT connected in `dsu_w[w]`!
    #        Since u and v are connected in G, there is a simple path P between u and v in G.
    #        Since u and v are NOT connected in G_w, P CANNOT consist solely of weight-w edges!
    #        Thus P MUST contain at least one edge of weight w' != w!
    #        When we add the edge (u, v, w), P + (u, v, w) is a simple cycle containing both weight w and weight w' != w!
    #        So a non-monochromatic cycle IS CREATED right at this step!

    # WAIT A SECOND!
    # IS IT REALLY THAT SIMPLE?!
    # Let's check this!
    # Invariant before the first non-monochromatic cycle:
    # "For every pair of vertices (u, v) in the same connected component of G, either:
    #  - every simple path between u and v in G is monochromatic of weight w (which happens iff u and v are in the same component of G_w), OR
    #  - there is NO monochromatic path between u and v in G (which happens iff u and v are in different components of G_w for ALL w)."
    # Let's verify this invariant by induction on the number of edges!
    # Base case (0 edges): Every component is a single vertex. Holds trivially.
    # Inductive step: Suppose the invariant holds for G, and we add edge e = (u, v, w).
    # 1. If u and v are in DIFFERENT components of G:
    #    e is a bridge between two components C_u and C_v.
    #    Every simple path in G + e that doesn't cross e stays in C_u or C_v (invariant holds by induction).
    #    Every simple path in G + e that crosses e has the form P_u + e + P_v, where P_u is in C_u and P_v is in C_v.
    #    This path is monochromatic of weight w iff P_u is monochromatic of weight w AND P_v is monochromatic of weight w,
    #    which by induction happens iff u' is in the same G_w-component as u AND v' is in the same G_w-component as v,
    #    which is exact! And if it's not monochromatic of weight w, can there be ANY other monochromatic path between u' and v'?
    #    No, because EVERY path between u' and v' must cross the bridge e (of weight w), so no path of weight w' != w can exist,
    #    and if a path of weight w existed, P_u and P_v would have to be weight w, making P_u + e + P_v weight w!
    #    So the invariant holds!
    # 2. If u and v are in the SAME component of G, and in the SAME component of G_w:
    #    By induction, EVERY simple path between u and v in G is monochromatic of weight w!
    #    Adding e = (u, v, w) only adds new simple paths of the form P_1 + e + P_2, which replaces a subpath between u and v (necessarily of weight w) with e (also of weight w).
    #    Thus the set of monochromatic paths and all simple cycles remain unchanged in weight composition!
    #    No non-monochromatic cycle is created, and the invariant continues to hold!
    # 3. If u and v are in the SAME component of G, and in DIFFERENT components of G_w:
    #    Since u and v are in the same component of G, there is a simple path P between u and v in G.
    #    Since u and v are in different components of G_w, P is NOT monochromatic of weight w, so P has at least one edge of weight w' != w.
    #    Therefore, P + e is a simple cycle in G + e with edge e of weight w and an edge of weight w' != w!
    #    Thus G + e has a non-monochromatic cycle, so G + e is engineered!

    # Let's double check parallel edges!
    # Suppose (1, 2, 2) is added, then (1, 2, 2) is added again:
    # 1st edge: dsu_total.find(1) != dsu_total.find(2) -> union in total and w=2. Output 0.
    # 2nd edge: dsu_total.find(1) == dsu_total.find(2), and dsu_w[2].find(1) == dsu_w[2].find(2) -> Output 0.
    # Suppose (1, 2, 2) is added, then (1, 2, 3) is added:
    # 1st edge: union in total and w=2. Output 0.
    # 2nd edge: dsu_total.find(1) == dsu_total.find(2), and dsu_w[3].find(1) != dsu_w[3].find(2) -> Output 1!
    # Indeed, two parallel edges of weights 2 and 3 form a 2-cycle of weights 2 and 3; increasing the weight-2 edge to 4 makes the weight-3 edge the unique MST!
    #
    # Let's double check self-loops! (If u_i == v_i)
    # Wait: constraints say 1 <= u_i, v_i <= n. Could u_i == v_i?
    # A self-loop is a cycle of length 1 (all edges in it have the same weight w_i, and it never enters any MSF).
    # Let's check what our logic does if u_i == v_i:
    # dsu_total.find(u) == dsu_total.find(u) (True)
    # dsu_w[w].find(u) == dsu_w[w].find(u) (True)
    # So it treats it as Subcase B1 (same component in G_w) and outputs 0! Which is 100% physically and mathematically right!
    #
    # Let's trace the sample input with our algorithm!
    # n = 6, m = 7
    # 1) 1 2 2: total(1)!=total(2) -> union total(1,2), union w2(1,2). ans: 0
    # 2) 1 3 2: total(1)!=total(3) -> union total(1,3), union w2(1,3). ans: 0
    # 3) 3 2 2: total(3)==total(2), w2(3)==w2(2) -> ans: 0
    # 4) 5 6 1: total(5)!=total(6) -> union total(5,6), union w1(5,6). ans: 0
    # 5) 3 5 1: total(3)!=total(5) -> union total(3,5), union w1(3,5). ans: 0
    # 6) 1 4 1: total(1)!=total(4) -> union total(1,4), union w1(1,4). ans: 0
    # 7) 1 5 1: total(1)==total(5) (both in {1,2,3,4,5,6}), w1(1) != w1(5) (w1 has {1,4} and {3,5,6}).
    #           Subcase B2 triggered! ans: 1!
    # Output: 0000001. Matches sample!

    # Implementation details for Time & Memory Limits (2s, 256MB, N, M <= 100,000):
    # We don't need full DSU arrays of size N for each weight w (which would take O(N*M) memory).
    # Instead, we can maintain a dictionary mapping `(w, u)` -> parent in `dsu_w`, or simply:
    # Since `dsu_w` only touches vertices that are endpoints of edges of weight `w`,
    # a single dictionary `parent_w = {}` keyed by `(w, u)` (or mapping `w -> dict`) uses O(M) memory total!
    # Even faster in Python: map each distinct weight `w` to a compact integer ID `0..K-1`,
    # or use a single `dict` `parent_w` where key is `(w << 17) | u` (since n <= 100,000 < 2^17 = 131,072)!
    # Using integer keys `(w << 17) | u` in a dict avoids tuple creation overhead and is super fast and memory-light!

    dsu_total = DSU(n)
    parent_w = {}

    def find_w(w, u):
        key = (w << 17) | u
        if key not in parent_w:
            return u
        path = []
        curr = u
        curr_key = key
        while curr_key in parent_w:
            p = parent_w[curr_key]
            if p == curr:
                break
            path.append(curr_key)
            curr = p
            curr_key = (w << 17) | curr
        for k in path:
            parent_w[k] = curr
        return curr

    ans = ['0'] * m
    for i in range(m):
        u, v, w, _ = edges[i]
        ru_tot = dsu_total.find(u)
        rv_tot = dsu_total.find(v)
        if ru_tot != rv_tot:
            dsu_total.parent[ru_tot] = rv_tot
            ru_w = find_w(w, u)
            rv_w = find_w(w, v)
            if ru_w != rv_w:
                parent_w[(w << 17) | ru_w] = rv_w
        else:
            ru_w = find_w(w, u)
            rv_w = find_w(w, v)
            if ru_w != rv_w:
                for j in range(i, m):
                    ans[j] = '1'
                break

    sys.stdout.write(''.join(ans) + '\n')


if __name__ == '__main__':
    solve()
