import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    m = int(data[0])
    s = int(data[1])

    # Check feasibility
    if s == 0:
        if m == 1:
            print("0 0")
        else:
            print("-1 -1")
        return
    if s > 9 * m:
        print("-1 -1")
        return

    # Smallest number
    smallest_digits = []
    remaining = s
    for i in range(m):
        lower = 1 if i == 0 else 0
        # We need remaining - d <= 9 * (m - i - 1)  =>  d >= remaining - 9*(m-i-1)
        min_digit = max(lower, remaining - 9 * (m - i - 1))
        smallest_digits.append(str(min_digit))
        remaining -= min_digit
    smallest = ''.join(smallest_digits)

    # Largest number
    largest_digits = []
    remaining = s
    for i in range(m):
        # Put as large as possible, but at most 9
        digit = min(9, remaining)
        largest_digits.append(str(digit))
        remaining -= digit
    largest = ''.join(largest_digits)

    print(f"{smallest} {largest}")

if __name__ == "__main__":
    solve()
