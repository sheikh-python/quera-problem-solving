import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    x = int(data[1])
    y = int(data[2])
    z = int(data[3])

    surplus_positions: list[int] = []
    deficit_positions: list[int] = []

    idx = 4
    for i in range(n):
        a = int(data[idx])
        b = int(data[idx + 1])
        idx += 2
        if a > b:
            surplus_positions.extend([i] * (a - b))
        elif b > a:
            deficit_positions.extend([i] * (b - a))

    s_len = len(surplus_positions)
    d_len = len(deficit_positions)

    # dp[i][j]: minimum cost to resolve the first i surplus units
    # and the first j deficit units.
    inf = 10**18
    dp = [[inf] * (d_len + 1) for _ in range(s_len + 1)]
    dp[0][0] = 0

    for i in range(s_len + 1):
        for j in range(d_len + 1):
            cur = dp[i][j]
            if i < s_len:
                # Discard one unit of surplus soil at cost Y
                val = cur + y
                if val < dp[i + 1][j]:
                    dp[i + 1][j] = val
            if j < d_len:
                # Buy one unit of soil for a deficit at cost X
                val = cur + x
                if val < dp[i][j + 1]:
                    dp[i][j + 1] = val
            if i < s_len and j < d_len:
                # Move one unit from surplus_positions[i] to deficit_positions[j]
                val = cur + z * abs(surplus_positions[i] - deficit_positions[j])
                if val < dp[i + 1][j + 1]:
                    dp[i + 1][j + 1] = val

    print(dp[s_len][d_len])


if __name__ == "__main__":
    solve()
