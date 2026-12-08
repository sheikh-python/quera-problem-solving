import sys


def format_trunc3(s: str) -> str:
    sign = ""
    if s.startswith("-"):
        sign = "-"
        s = s[1:]
    elif s.startswith("+"):
        s = s[1:]

    if "." in s:
        int_part, frac_part = s.split(".", 1)
    else:
        int_part, frac_part = s, ""

    int_part = int_part.lstrip("0") or "0"
    frac_part = (frac_part + "000")[:3]

    if int_part == "0" and frac_part == "000":
        sign = ""

    return f"{sign}{int_part}.{frac_part}"


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    tokens = data[1 : 1 + n]

    min_val = float("inf")
    max_val = float("-inf")
    min_str = ""
    max_str = ""
    total = 0.0

    for tok in tokens:
        val = float(tok)
        total += val
        if val > max_val:
            max_val = val
            max_str = tok
        if val < min_val:
            min_val = val
            min_str = tok

    avg = total / n
    avg_int = int(avg * 1000.0 + (1e-9 if avg >= 0 else -1e-9))
    avg_sign = "-" if avg_int < 0 else ""
    avg_abs = abs(avg_int)
    avg_formatted = f"{avg_sign}{avg_abs // 1000}.{avg_abs % 1000:03d}"

    max_formatted = format_trunc3(max_str)
    min_formatted = format_trunc3(min_str)

    sys.stdout.buffer.write(
        f"Max: {max_formatted}\r\nMin: {min_formatted}\r\nAvg: {avg_formatted}".encode(
            "ascii"
        )
    )


if __name__ == "__main__":
    solve()
