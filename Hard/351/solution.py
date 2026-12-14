import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    n = int(data[0])
    words = data[1:1 + n]
    bits = data[1 + n] if len(data) > 1 + n else b""

    # Sort with the special comparator:
    #  - strings containing 'moji' (case-insensitive) come first
    #  - otherwise standard lexicographic (byte / ASCII) order
    # Python's byte comparison already matches the required dictionary order
    # (uppercase letters sort before lowercase ones).
    words.sort(key=lambda w: (0 if b'moji' in w.lower() else 1, w))

    # B[m] = number of bits produced by mergeSort on a segment of length m
    #   B[0] = B[1] = 0
    #   B[m] = B[m//2] + B[m - m//2] + m   (the final merge emits m bits)
    B = [0] * (n + 1)
    for m in range(2, n + 1):
        h = m >> 1
        B[m] = B[h] + B[m - h] + m

    sys.setrecursionlimit(1000000)

    # Reverse the whole mergeSort process.
    # 'seg' is the (fully sorted) segment that mergeSort would output.
    # The bits for this segment occupy bits[bit_lo : bit_lo + B[len(seg)]],
    # laid out as: [left subtree bits][right subtree bits][this merge's bits].
    def rev(seg, bit_lo):
        m = len(seg)
        if m <= 1:
            return seg

        left_size = m >> 1
        # start of this merge's own bits (the last m bits of the segment's range)
        mb_lo = bit_lo + B[left_size] + B[m - left_size]

        # Undo the merge: bit 0 -> element came from left half, 1 -> right half,
        # preserving the order in which they appear in the sorted segment.
        L = []
        R = []
        aL = L.append
        aR = R.append
        for c, val in zip(bits[mb_lo:mb_lo + m], seg):
            if c == 48:          # '0'
                aL(val)
            else:                # '1'
                aR(val)

        left = rev(L, bit_lo)
        right = rev(R, bit_lo + B[left_size])
        left.extend(right)       # original order = original_left ++ original_right
        return left

    original = rev(words, 0)

    out = sys.stdout.buffer
    out.write(b'\n'.join(original))
    if original:
        out.write(b'\n')


main()
