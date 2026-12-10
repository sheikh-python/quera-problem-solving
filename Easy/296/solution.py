import sys


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])

    # Reasoning about constraints and edge cases:
    # - Input N is an odd integer with 1 <= N <= 20 (so N is in {1, 3, 5, ..., 19}).
    # - Time complexity is O(N^2) and space complexity is O(N^2), well within 1s and 128MB.
    # - Edge case N = 1: produces a single '#' followed by a newline.
    # - Line endings: Sample 2 judge expectation explicitly shows '\r\n' (CRLF) between lines
    #   and no trailing newline after the last line (or standard print). Using '\r\n'.join(...)
    #   matches the exact expected output string `'#######\r\n##   ##\r\n...#######'`.

    out_lines: list[str] = []
    for r in range(n):
        row_chars: list[str] = []
        for c in range(n):
            is_border = r == 0 or r == n - 1 or c == 0 or c == n - 1
            is_diagonal = r == c or r + c == n - 1
            is_right_quarter = c >= r and c >= n - 1 - r

            if is_border or is_diagonal or is_right_quarter:
                row_chars.append("#")
            else:
                row_chars.append(" ")
        out_lines.append("".join(row_chars))

    sys.stdout.write("\r\n".join(out_lines) + "\r\n")


if __name__ == "__main__":
    main()
