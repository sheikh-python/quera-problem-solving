import sys

def to_base(n, base):
    if n == 0:
        return [0]
    digits = []
    while n > 0:
        digits.append(n % base)
        n //= base
    digits.reverse()
    return digits

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    a = int(data[0])
    b = int(data[1])
    
    digits = to_base(a, b)
    
    # sum1: digits at even indices (0-based) starting from left (most significant)
    # sum2: digits at odd indices
    sum1 = 0
    sum2 = 0
    for i, d in enumerate(digits):
        if i % 2 == 0:
            sum1 += d
        else:
            sum2 += d
    
    if sum1 == sum2:
        print("Yes")
    else:
        print("No")

if __name__ == "__main__":
    main()
