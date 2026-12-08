import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    strings = data[1:1 + n]
    if not strings:
        return

    first = strings[0]
    L = len(first)

    # Try all substrings of the first string from longest to shortest
    for length in range(L, 0, -1):
        for i in range(L - length + 1):
            sub = first[i:i + length]
            ok = True
            for s in strings[1:]:
                if sub in s or sub[::-1] in s:
                    continue
                ok = False
                break
            if ok:
                print(sub)
                return
    # If no common substring exists, output nothing

if __name__ == "__main__":
    main()
