import sys

def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    heights = list(map(int, data[1:1+n]))
    
    # f[j] = first index k > j such that heights[k] >= heights[j], or -1 if none
    f = [-1] * n
    stack = []
    for j in range(n - 1, -1, -1):
        while stack and heights[stack[-1]] < heights[j]:
            stack.pop()
        if stack:
            f[j] = stack[-1]
        else:
            f[j] = -1
        stack.append(j)
    
    value = [0] * n
    for j in range(n - 1):
        k = f[j]
        if k != -1 and heights[k] > heights[j]:
            value[k] += 1
    
    print(' '.join(map(str, value)))

if __name__ == "__main__":
    solve()
