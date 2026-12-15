import sys

def solve():
    s = sys.stdin.readline().strip()
    balance = 0
    ans = 0
    for ch in s:
        if ch == '(':
            balance += 1
        else:
            if balance > 0:
                balance -= 1
            else:
                ans += 1
                balance += 1
    ans += balance // 2
    print(ans)

if __name__ == "__main__":
    solve()
