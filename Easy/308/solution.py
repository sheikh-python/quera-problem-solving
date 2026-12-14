import sys
sys.setrecursionlimit(200000)

def IsPalindrome(s: str) -> int:
    def check(l: int, r: int) -> int:
        if l >= r:
            return 1
        if s[l] == s[r]:
            return check(l + 1, r - 1)
        return 0
    return check(0, len(s) - 1)

def main() -> None:
    line = sys.stdin.readline().rstrip('\n')
    # keep only alphanumeric characters, ignore case
    filtered = ''.join(ch.lower() for ch in line if ch.isalnum())
    print("YES" if IsPalindrome(filtered) else "NO")

if __name__ == "__main__":
    main()
