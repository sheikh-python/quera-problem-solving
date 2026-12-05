import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    
    # Number of tilings of 3xn board with dominoes.
    # Only even n have non-zero tilings.
    if n % 2 == 1:
        print(0)
        return
    
    m = n // 2
    # dp[i] = number of tilings of 3 x (2i) board
    dp = [0] * (m + 1)
    dp[0] = 1
    if m >= 1:
        dp[1] = 3
    for i in range(2, m + 1):
        dp[i] = 4 * dp[i-1] - dp[i-2]
    
    # The student's program prints twice the actual answer.
    print(2 * dp[m])

if __name__ == "__main__":
    solve()
