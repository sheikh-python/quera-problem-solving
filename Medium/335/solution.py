import sys

def parse_set(s: str, i: int) -> tuple[list, int]:
    """Parse a set starting at index i (s[i] == '{').
    Returns (members_list, next_index_after_closing_brace)."""
    i += 1  # skip opening '{'
    members = []
    while i < len(s) and s[i] != '}':
        if s[i] == '{':
            child, i = parse_set(s, i)
            members.append(child)
        elif s[i].isdigit():
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            members.append(int(s[i:j]))
            i = j
        else:
            # Skip commas or any unexpected characters
            i += 1
    return members, i + 1  # i+1 points past the closing '}'

def compute(node: list, outputs: list[int]) -> int:
    """Recursively compute sums for nested sets.
    Appends each set's total to outputs in post-order (innermost first, left-to-right)."""
    total = 0
    for member in node:
        if isinstance(member, list):
            sub_sum = compute(member, outputs)
            total += sub_sum
        else:
            total += member
    outputs.append(total)
    return total

def main() -> None:
    data = sys.stdin.read()
    if not data:
        return
    # Strip all whitespace to handle arbitrary spaces around braces/commas/numbers
    s = ''.join(data.split())
    if not s:
        return
    root, _ = parse_set(s, 0)
    outputs: list[int] = []
    compute(root, outputs)
    # Use binary stdout to preserve exact \r\n line endings without platform translation
    result = '\r\n'.join(map(str, outputs)) + '\n'
    sys.stdout.buffer.write(result.encode('utf-8'))

if __name__ == '__main__':
    main()
