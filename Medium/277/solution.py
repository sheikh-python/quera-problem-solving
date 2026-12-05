def main() -> None:
    n = int(input().strip())
    s = str(n)
    max_len = len(s)

    total = 0

    # numbers with length less than max_len are all <= n
    for L in range(1, max_len):
        total += 1 << (L - 1)  # 2^(L-1)

    # numbers with length equal to max_len
    L = max_len
    prefix = '1'  # first digit must be 1
    for mask in range(1 << (L - 1)):
        digits = list(prefix)
        for i in range(L - 1):
            # take the i-th bit from most significant to least
            if (mask >> (L - 2 - i)) & 1:
                digits.append('1')
            else:
                digits.append('0')
        num = int(''.join(digits))
        if num <= n:
            total += 1

    print(total)


if __name__ == "__main__":
    main()
