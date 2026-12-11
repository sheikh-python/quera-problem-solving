import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    
    if n == 1:
        print("1")
        return
    
    factors = []
    
    # Factor out 2
    cnt = 0
    while n % 2 == 0:
        cnt += 1
        n //= 2
    if cnt:
        factors.append(f"2^{cnt}" if cnt > 1 else "2")
    
    # Factor odd numbers
    i = 3
    while i * i <= n:
        cnt = 0
        while n % i == 0:
            cnt += 1
            n //= i
        if cnt:
            factors.append(f"{i}^{cnt}" if cnt > 1 else str(i))
        i += 2
    
    # Remaining prime factor
    if n > 1:
        factors.append(str(n))
    
    print("*".join(factors))

if __name__ == "__main__":
    solve()
