import sys

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    a = int(data[0])
    b = int(data[1])
    print(gcd(a, b))

if __name__ == "__main__":
    main()
