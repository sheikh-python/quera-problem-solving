import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    MOD = 1000000007
    INV2 = 500000004

    n = int(data[0])
    q = int(data[1])

    # Precompute prefix sums of initial array modulo MOD
    pref0 = [0] * (n + 1)
    s = 0
    idx = 2
    for i in range(1, n + 1):
        s += int(data[idx])
        if s >= MOD:
            s %= MOD
        pref0[i] = s
        idx += 1

    # Maintain difference array d of the array a[1..n]:
    # Initially a_added[i] = 0 for all i.
    # For an update add(l, r):
    #   a[i] += (i - l + 1) for l <= i <= r
    # Let d[i] = a[i] - a[i-1] (with a[0] = 0, a[n+1] = 0).
    # Then:
    #   d[l] += 1
    #   d[i] += 1 for l < i <= r
    #   d[r+1] -= (r - l + 1)
    #
    # Now let c[i] = d[i] - d[i-1] be the second difference array (1 <= i <= n+2):
    #   c[l] += 1
    #   c[r+1] -= (r - l + 2)
    #   c[r+2] += (r - l + 1)
    #
    # Notice that:
    #   d[k] = sum_{i=1}^k c[i]
    #   a[j] = sum_{k=1}^j d[k] = sum_{i=1}^j (j - i + 1) * c[i]
    #   S(x) = sum_{j=1}^x a[j]
    #        = sum_{i=1}^x c[i] * sum_{j=i}^x (j - i + 1)
    #        = sum_{i=1}^x c[i] * (x - i + 1) * (x - i + 2) / 2
    #
    # Expanding (x - i + 1)(x - i + 2):
    #   = (x + 1)(x + 2) - (2x + 3)*i + i^2
    #
    # Therefore, 2 * S(x) = (x+1)(x+2) * sum_{i=1}^x c[i]
    #                     - (2x+3)     * sum_{i=1}^x (i * c[i])
    #                     + 1          * sum_{i=1}^x (i^2 * c[i])
    #
    # We only need 3 Fenwick trees of size n + 2 storing:
    #   bit0: c[i]
    #   bit1: i * c[i]
    #   bit2: i^2 * c[i]

    size = n + 2
    bit0 = [0] * (size + 1)
    bit1 = [0] * (size + 1)
    bit2 = [0] * (size + 1)

    def add_point(pos, val):
        v0 = val % MOD
        v1 = (v0 * pos) % MOD
        v2 = (v1 * pos) % MOD
        i = pos
        while i <= size:
            bit0[i] = (bit0[i] + v0) % MOD
            bit1[i] = (bit1[i] + v1) % MOD
            bit2[i] = (bit2[i] + v2) % MOD
            i += i & -i

    def prefix_sum(x):
        if x <= 0:
            return 0
        s0 = 0
        s1 = 0
        s2 = 0
        i = x
        while i > 0:
            s0 += bit0[i]
            s1 += bit1[i]
            s2 += bit2[i]
            i -= i & -i
        s0 %= MOD
        s1 %= MOD
        s2 %= MOD

        c0 = ((x + 1) * (x + 2)) % MOD
        c1 = (2 * x + 3) % MOD
        two_s = (c0 * s0 - c1 * s1 + s2) % MOD
        return (pref0[x] + two_s * INV2) % MOD

    out = []
    for _ in range(q):
        op = data[idx]
        l = int(data[idx + 1])
        r = int(data[idx + 2])
        idx += 3

        if op == b"add":
            length = r - l + 1
            add_point(l, 1)
            add_point(r + 1, -(length + 1))
            add_point(r + 2, length)
        else:
            ans = (prefix_sum(r) - prefix_sum(l - 1)) % MOD
            out.append(str(ans))

    sys.stdout.write("\n".join(out) + ("\n" if out else ""))

if __name__ == "__main__":
    solve()
