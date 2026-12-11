x = float(input().strip())
n = int(input().strip())

total = 0.0
term = 1.0
for k in range(n):
    total += term
    term *= x / (k + 1)

print("{:.3f}".format(total))
