import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    l = int(data[1])
    k = int(data[2])
    a = [int(x) for x in data[3:3 + n]]
    
    # If k == 1, every non-empty contiguous subarray has at least 1 distinct element
    if k == 1:
        print(l * (l + 1) // 2)
        return

    # b_i = a_{i % n} + (i // n) * n
    # For each element at index i, let prev[i] be the largest index j < i such that b_j == b_i (or -1 if none).
    # Notice that b_j == b_i implies a_{j % n} - a_{i % n} == ((i // n) - (j // n)) * n.
    # Since b_{i + n} = b_i + n, the pattern of prev distances repeats with period n once i >= 2*n
    # (actually, if a_r1 - a_r2 = d * n for d > 0, the match is at block diff d).
    # Even simpler: we can explicitly build the first min(l, (max_diff + 2) * n) elements, or even simpler:
    # For any r in 0..n-1, b_{q*n + r} = a_r + q*n.
    # We only care about the MOST RECENT occurrence of value v = a_r + q*n before index q*n + r.
    # Since elements in the same residue class r strictly increase by n each block (q*n + r has value a_r + q*n),
    # for a fixed r, the values are a_r, a_r + n, a_r + 2n, ...
    # Can a value v = a_r + q*n appear earlier at some q'*n + r' < q*n + r?
    # Yes, if a_{r'} + q'*n = a_r + q*n  =>  q - q' = (a_{r'} - a_r) / n.
    # Note that q - q' is a FIXED constant D(r', r) = (a_{r'} - a_r) // n (when divisible by n)!
    # Thus, for i = q*n + r with q >= 1, the distance i - prev[i] is completely periodic with period n
    # once q is large enough? Wait: what if D(r', r) is huge (e.g. 10^9)? Then q' = q - D(r', r) >= 0 only when q >= D(r', r)!
    # Wait: if D(r', r) is huge, say 10^8, then for q < 10^8, there is NO match from r', and for q >= 10^8, there IS a match!
    # So there can be up to O(n^2) "events" where a new (r', r) pair becomes active as q increases!
    
    # Let's check! For a given r, which r' can be the *closest* previous occurrence of b_{q*n + r}?
    # For a fixed q, candidate previous indices j < q*n + r with b_j = a_r + q*n are:
    # j = q'*n + r' where q' = q - (a_{r'} - a_r)/n, provided (a_{r'} - a_r) % n == 0 and 0 <= q'*n + r' < q*n + r.
    # Condition q'*n + r' < q*n + r:
    #   - If r' < r: requires q' <= q, i.e., d = q - q' >= 0.
    #   - If r' >= r: requires q' < q, i.e., d = q - q' >= 1.
    # We want the LARGEST such j, which means the SMALLEST valid d = q - q' (and if tied on d, largest r', though two distinct r' cannot have the same a_{r'} - d*n unless a_{r1} == a_{r2}, in which case same d and larger r' gives larger j).
    # Notice that for a fixed r, as q increases from 0 to Q_max = (l - 1) // n:
    # A candidate (d, r') is valid iff q >= d (and d >= 0 if r' < r else d >= 1).
    # As q increases, MORE candidates (d, r') become valid (whenever q reaches d)!
    # Since we want the MINIMUM valid d, once a candidate with smaller d becomes valid at q = d,
    # it permanently beats all candidates with larger d for all future q >= d!
    # And there are at most n candidates for a fixed r (one for each r' in 0..n-1).
    # Even better: across ALL r in 0..n-1, there are at most n^2 pairs (r', r), so at most n^2 values of q where
    # the behavior of prev[q*n + r] changes!
    
    # Wait: let's see how the two-pointer window [L, R] behaves!
    # For each R from 0 to l - 1, let L(R) be the minimum index <= R such that b[L(R)..R] has < k distinct elements.
    # Wait: we want subarrays with >= k distinct elements.
    # For a fixed R, let start(R) be the LARGEST index <= R such that b[start(R)..R] has >= k distinct elements
    # (or -1 if even b[0..R] has < k distinct elements).
    # Then the valid left endpoints for right endpoint R are 0, 1, ..., start(R), giving start(R) + 1 subarrays!
    # Also note start(R) is non-decreasing with R: start(0) <= start(1) <= ... <= start(l - 1).
    
    # Let's check how fast distinct elements grow!
    # In any block of n consecutive elements, how many distinct elements are there?
    # Wait: could all elements in b be equal?
    # Suppose a = [0, n, 2n, 3n, ...]? No, for i = 0, b_0 = 0; i = 1, b_1 = n; i = n, b_n = 0 + n = n!
    # In general, for a fixed value v, how many times can v appear in b?
    # In each residue class r, b_{q*n + r} = a_r + q*n is STRICTLY INCREASING with q!
    # Therefore, ANY value v can appear AT MOST ONCE per residue class r!
    # That means ANY value v appears AT MOST n times in the ENTIRE infinite sequence b!
    # Consequently, any subarray of length M has at least ceil(M / n) distinct elements!
    # Since k <= n? WAIT: Is k <= n?!
    # Look at constraints: 1 <= n <= 2000, 1 <= k <= l <= 10^9, n <= l.
    # k CAN BE GREATER THAN n! (e.g., Sample 3: n = 3, l = 10, k = 1, wait: what if n = 3, l = 10^9, k = 500000?)
    # Since every value appears at most n times in the ENTIRE sequence b, ANY subarray of length >= (k - 1) * n + 1
    # MUST contain at least k distinct elements!
    # Wait: what is (k - 1) * n + 1 when k = 10^9 and n = 2000? That's 2 * 10^12 > l, so not always small.
    
    # Let's analyze the structure of b_i!
    # Group indices by residue r = i % n:
    # For each r, b_{q*n + r} = a_r + q*n.
    # Notice that the set of values in residue class r is an arithmetic progression with step n:
    # { a_r + q*n : 0 <= q <= q_max(r) }, where q_max(r) = (l - 1 - r) // n.
    # Two residue classes r1 and r2 intersect in values iff a_{r1} % n == a_{r2} % n!
    # If a_{r1} % n != a_{r2} % n, they NEVER share any value!
    # So the indices {0, 1, ..., l-1} partition completely into independent groups based on (a_{i % n} % n)!
    # Within a single residue class mod n (say a_r ≡ rem (mod n)), let c_r = (a_r - rem) // n.
    # Then b_{q*n + r} = rem + (c_r + q) * n.
    # Dividing by n (after subtracting rem), the value of b_{q*n + r} is simply represented by the integer:
    # V(q, r) = c_r + q !
    
    # Look how clean V(q, r) = c_r + q is!
    # For a fixed remainder `rem`:
    # Each residue r in this group contributes an interval of consecutive integers:
    # I_r = [c_r, c_r + q_max(r)].
    # Two indices i1 = q1*n + r1 and i2 = q2*n + r2 (in the same `rem` group) have b_{i1} == b_{i2}
    # IF AND ONLY IF c_{r1} + q1 == c_{r2} + q2!
    
    # Now, let's look at ANY window [L, R] of indices in [0, l - 1]!
    # How many distinct values are in b[L..R]?
    # For a fixed `rem` group, the values present in b[L..R] from residue r are:
    # Let [q_low(r), q_high(r)] be the range of q such that L <= q*n + r <= R.
    # (If no such q exists, residue r contributes nothing.)
    # Otherwise, residue r contributes the contiguous integer interval:
    # [c_r + q_low(r), c_r + q_high(r)] !
    # And the total number of distinct values in b[L..R] is simply:
    # Sum over all `rem` groups of: | Union_{r in group} [c_r + q_low(r), c_r + q_high(r)] | !
    
    # WAIT A SECOND!
    # Look at [q_low(r), q_high(r)] as a function of L and R:
    # Write L = qL * n + rL  (where 0 <= rL < n)
    # Write R = qR * n + rR  (where 0 <= rR < n)
    # Assume R - L >= n (if R - L < n, we can just simulate directly in O(n) steps!).
    # When qR > qL:
    # - For r >= rL: q_low(r) = qL, else q_low(r) = qL + 1.
    # - For r <= rR: q_high(r) = qR, else q_high(r) = qR - 1.
    # Notice that for EVERY r, q_high(r) - q_low(r) is either (qR - qL - 1), (qR - qL), or (qR - qL + 1)!
    # Specifically, let D = qR - qL >= 1.
    # Every interval [c_r + q_low(r), c_r + q_high(r)] has length D, D+1, or D+2 (in terms of integer count)!
    # Even better: Fix rL and rR, and fix D = qR - qL!
    # If we shift qL -> qL + 1 and qR -> qR + 1 (keeping rL, rR, and D = qR - qL FIXED):
    # Every single interval [c_r + q_low(r), c_r + q_high(r)] shifts by +1!
    # Therefore, the size of the union of these intervals is COMPLETELY INVARIANT to qL,
    # depending ONLY on (rL, rR, D) !
    
    # WAIT WHAT?! Let's double check that!
    # Suppose L = qL * n + rL and R = (qL + D) * n + rR, with 0 <= L <= R < l.
    # For any r in 0..n-1:
    # Smallest q with q*n + r >= qL*n + rL is:
    #   q_low(r) = qL + (1 if r < rL else 0)
    # Largest q with q*n + r <= (qL + D)*n + rR is:
    #   q_high(r) = qL + D - (1 if r > rR else 0)
    # The interval of integers contributed by r is:
    #   [c_r + qL + (r < rL), c_r + qL + D - (r > rR)]
    #   = qL + [c_r + (r < rL), c_r + D - (r > rR)] !
    # Every interval in the union has the EXACT SAME additive constant `+ qL`!
    # Adding a constant `qL` to every interval in a union of intervals translates the entire union by `qL`,
    # which DOES NOT CHANGE THE SIZE OF THE UNION AT ALL!
    
    # MIND BLOWN! Let's verify this!
    # Does the number of distinct elements in b[L..R] depend ONLY on:
    #   rL = L % n,
    #   rR = R % n,
    #   D = (R // n) - (L // n) ?!
    # YES! For ANY 0 <= L <= R < l, the number of distinct elements in b[L..R] is f(rL, rR, D) where:
    #   rL = L % n
    #   rR = R % n
    #   D = (R // n) - (L // n)
    # Let's check edge cases of this formula!
    # Case 1: D == 0 (so L and R are in the same block, rL <= rR):
    #   q_low(r) = qL + (r < rL)
    #   q_high(r) = qL - (r > rR)
    #   For r < rL: q_low = qL + 1 > q_high = qL -> empty!
    #   For r > rR: q_low = qL > q_high = qL - 1 -> empty!
    #   For rL <= r <= rR: q_low = qL, q_high = qL -> single point c_r + qL!
    #   Shifting by -qL gives single point c_r for rL <= r <= rR, and empty otherwise!
    #   Exact match!
    # Case 2: D == 1, rL > rR (e.g., L = n - 1, R = n, so qL = 0, rL = n - 1, qR = 1, rR = 0):
    #   For r = n - 1: r >= rL and r > rR => q_low = qL, q_high = qL + 1 - 1 = qL -> single point c_{n-1} + qL.
    #   For r = 0: r < rL and r <= rR => q_low = qL + 1, q_high = qL + 1 -> single point c_0 + qL + 1.
    #   For 0 < r < n - 1: r < rL and r > rR => q_low = qL + 1, q_high = qL -> empty!
    #   Exact match!
    
    # This means the distinct count function dist(L, R) = F(L % n, R % n, (R // n) - (L // n))
    # is COMPLETELY TRANSLATION-INVARIANT by multiples of n:
    #   dist(L + n, R + n) == dist(L, R) for ALL L, R!
    
    # Let's check what this implies for start(R), the largest L <= R such that dist(L, R) >= k!
    # Since dist(L + n, R + n) == dist(L, R):
    # For any R >= n:
    #   start(R) = start(R - n) + n  (whenever start(R - n) >= 0)!
    # Wait: what if start(R - n) == -1 (meaning dist(0, R - n) < k)?
    # Then for R, dist(n, R) = dist(0, R - n) < k, so start(R) < n, which means start(R) is in [0, n - 1]
    # (or still -1 if dist(0, R) < k)!
    # Once R becomes large enough that start(R) >= 0, say R0 is the first R where start(R0) >= 0:
    # Actually, since start(R) is non-decreasing with R:
    # Let R_first be the smallest R such that dist(0, R) >= k.
    # If R_first >= l (i.e. dist(0, l - 1) < k), then NO subarray has >= k distinct elements, answer is 0!
    # Otherwise, for R = R_first, start(R_first) >= 0.
    # For every R >= R_first + n:
    #   Since start(R - n) >= start(R_first) >= 0, we have dist(start(R - n), R - n) >= k,
    #   so dist(start(R - n) + n, R) >= k, and dist(start(R - n) + n + 1, R) = dist(start(R - n) + 1, R - n) < k!
    #   Therefore, for ALL R >= R_first + n:
    #     start(R) = start(R - n) + n !
    
    # HOLD ON! Let's verify that!
    # Is it really true that once R >= R_first + n, start(R) = start(R - n) + n ALWAYS?!
    # Proof:
    # Let s = start(R - n). Since R - n >= R_first, s >= 0.
    # By definition of start(R - n):
    #   1) 0 <= s <= R - n, and dist(s, R - n) >= k.
    #   2) Either s == R - n (which means k == 1, already handled), or dist(s + 1, R - n) < k.
    # Now consider R:
    #   1) s + n <= R, and dist(s + n, R) = dist(s, R - n) >= k.
    #   2) Since s + n + 1 <= R (for k >= 2), dist(s + n + 1, R) = dist(s + 1, R - n) < k.
    # Since dist(L, R) is monotonically non-increasing as L increases,
    # s + n is the UNIQUE largest index L <= R with dist(L, R) >= k!
    # Hence start(R) = start(R - n) + n for ALL R >= R_first + n!
    
    # This means we ONLY need to find start(R) for R up to R_first + n - 1!
    # Wait: how large can R_first be?!
    # Let's check: R_first is the smallest R such that b[0..R] has >= k distinct elements.
    # In b[0..R], each residue class r in 0..n-1 contributes the interval [c_r, c_r + q_high(r)].
    # Notice that for R = q * n + rR, each residue r contributes an interval of length q or q + 1.
    # At least one residue r contributes an interval of length >= q, so dist(0, R) >= q.
    # Thus R_first <= k * n !
    # Wait: k can be up to 10^9, and n can be up to 2000, so k * n can be 2 * 10^12 (though R_first < l <= 10^9).
    # We CANNOT step R one by one up to 10^9!
    # Instead, we can binary search for R_first in [0, l - 1] in O(log l) evaluations of dist(0, R),
    # and once we have R_first, we only need to compute start(R) for n consecutive values of R:
    #   R in [R_first, min(l - 1, R_first + n - 1)] !
    # For those n values of R, we can ALSO find start(R) using binary search (or two pointers where L increases by at most n total across all n values of R)!
    # Wait: if we find start(R_first) by binary search on L in [0, R_first] in O(log l) calls to dist(L, R_first),
    # then for R = R_first + 1, ..., min(l - 1, R_first + n - 1):
    # Since start(R_first + n) = start(R_first) + n, as R increases by n steps, start(R) increases by AT MOST n steps total!
    # That means a simple two-pointer loop advancing L from start(R_first) while dist(L + 1, R) >= k
    # will do AT MOST 2 * n calls to dist(L, R) in total!
    
    # Let's check the complexity of evaluating dist(L, R) once!
    # Given L and R (0 <= L <= R < l):
    # We have n residue classes r in 0..n-1.
    # Each r belongs to a group defined by `rem = a[r] % n`.
    # Within each `rem` group, r gives an interval [A_r, B_r] where:
    #   A_r = c_r + (1 if r < rL else 0)
    #   B_r = c_r + D - (1 if r > rR else 0)
    # (Only include r if A_r <= B_r.)
    # Notice that c_r = (a[r] - rem) // n can be PRE-SORTED in ascending order within each `rem` group!
    # Look at A_r = c_r + (1 if r < rL else 0):
    # Since c_r is already sorted in non-decreasing order:
    # c_{r_1} <= c_{r_2} implies A_{r_1} <= c_{r_1} + 1 <= c_{r_2} + 1.
    # The ONLY way A_{r_1} > A_{r_2} is if c_{r_1} == c_{r_2} and r_1 < rL <= r_2, in which case A_{r_1} = A_{r_2} + 1!
    # Even simpler: if we sort each `rem` group by (c_r, -r) once at the beginning:
    # Then for any fixed rL, A_r = c_r + (r < rL) is ALREADY SORTED in non-decreasing order!
    # Let's verify that!
    # Suppose (c_1, -r_1) < (c_2, -r_2):
    # - If c_1 < c_2: then c_1 + 1 <= c_2, so A_1 <= c_1 + 1 <= c_2 <= A_2. Holds!
    # - If c_1 == c_2: then -r_1 < -r_2 => r_1 > r_2.
    #   Since r_1 > r_2, (r_1 < rL) <= (r_2 < rL), so c_1 + (r_1 < rL) <= c_2 + (r_2 < rL). Holds!
    # WHOA! Sorting each `rem` group by (c_r, -r) ONCE at the start guarantees that A_r is ALWAYS sorted
    # for EVERY possible L and R without ANY sorting inside dist(L, R)!
    # Therefore, computing the union length of intervals in each `rem` group is a single linear pass over the group!
    # Total time for one call to dist(L, R) is O(n)!
    
    # Let's check total time complexity!
    # - Preprocessing: O(n log n)
    # - Binary search for R_first: O(log l) calls to dist(0, R) -> O(n log l)
    # - Binary search for start(R_first): O(log l) calls to dist(L, R_first) -> O(n log l)
    # - Two-pointer scan for R from R_first + 1 to min(l - 1, R_first + n - 1): at most 2n calls to dist(L, R) -> O(n^2)
    # - Summing arithmetic progressions for remaining R up to l - 1: O(n)
    # Total time: O(n^2 + n log l)!
    # With n <= 2000 and l <= 10^9:
    #   n^2 = 4 * 10^6 operations, n log l ≈ 6 * 10^4 operations!
    # In Python 3.12, 2000 iterations of a simple linear loop inside ~2060 calls to dist(L, R) is ~4 * 10^6 iterations,
    # which runs in ~0.15 - 0.25 seconds (well under the 1.0 second limit)!
    
    # Let's optimize dist(L, R) in Python so it is super fast!
    # Group indices by rem = a[r] % n.
    groups_dict = {}
    for r, val in enumerate(a):
        rem = val % n
        c = (val - rem) // n
        if rem not in groups_dict:
            groups_dict[rem] = []
        groups_dict[rem].append((c, -r, r))
    
    # Store groups as flat lists of (c, r) sorted by (c, -r)
    groups = []
    for rem_list in groups_dict.values():
        rem_list.sort()
        groups.append([(c, r) for c, _, r in rem_list])

    def count_distinct(L: int, R: int) -> int:
        qL, rL = divmod(L, n)
        qR, rR = divmod(R, n)
        D = qR - qL
        total = 0
        for grp in groups:
            cur_l = 1
            cur_r = 0  # represents empty current interval (cur_l > cur_r)
            for c, r in grp:
                al = c + (1 if r < rL else 0)
                ar = c + D - (1 if r > rR else 0)
                if al <= ar:
                    if cur_l > cur_r:
                        cur_l = al
                        cur_r = ar
                    elif al <= cur_r + 1:
                        if ar > cur_r:
                            cur_r = ar
                    else:
                        total += cur_r - cur_l + 1
                        cur_l = al
                        cur_r = ar
            if cur_l <= cur_r:
                total += cur_r - cur_l + 1
        return total

    # Quick check: if even [0, l - 1] has fewer than k distinct elements, answer is 0
    if count_distinct(0, l - 1) < k:
        print(0)
        return

    # Binary search for R_first: smallest R in [0, l - 1] such that count_distinct(0, R) >= k
    lo, hi = 0, l - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if count_distinct(0, mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    R_first = lo

    # Binary search for start(R_first): largest L in [0, R_first] such that count_distinct(L, R_first) >= k
    lo, hi = 0, R_first
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if count_distinct(mid, R_first) >= k:
            lo = mid
        else:
            hi = mid - 1
    cur_L = lo

    # Collect start(R) for R in [R_first, end_R] where end_R = min(l - 1, R_first + n - 1)
    end_R = min(l - 1, R_first + n - 1)
    starts = [cur_L]
    for R in range(R_first + 1, end_R + 1):
        while cur_L + 1 <= R and count_distinct(cur_L + 1, R) >= k:
            cur_L += 1
        starts.append(cur_L)

    # Now for any R >= R_first:
    # Let offset = (R - R_first) % n, and block = (R - R_first) // n.
    # Then R = (R_first + offset) + block * n, and start(R) = starts[offset] + block * n.
    # Number of valid subarrays ending at R is start(R) + 1.
    total_R = l - R_first
    full_cycles, rem_R = divmod(total_R, n)
    
    ans = 0
    for offset in range(n):
        cnt = full_cycles + (1 if offset < rem_R else 0)
        if cnt == 0:
            break
        # Sum of (starts[offset] + 1 + b * n) for b = 0 .. cnt - 1
        base = starts[offset] + 1
        ans += cnt * base + n * (cnt * (cnt - 1) // 2)

    print(ans)

if __name__ == '__main__':
    solve()
