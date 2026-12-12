import sys


def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return

    s = data[0].decode('utf-8', errors='surrogateescape')

    for raw_line in data[1:]:
        line = raw_line.decode('utf-8', errors='surrogateescape').strip()
        if not line:
            continue

        if line == 'EXIT':
            break
        elif line == 'PRINT':
            sys.stdout.write(s + '\n')
        elif line == 'REVERSE':
            s = s[::-1]
        elif line.startswith('SHIFT-R '):
            n = int(line.split()[1])
            if s:
                n %= len(s)
                if n:
                    s = s[-n:] + s[:-n]
        elif line.startswith('SHIFT-L '):
            n = int(line.split()[1])
            if s:
                n %= len(s)
                if n:
                    s = s[n:] + s[:n]
        elif line.startswith('EXTEND '):
            n = int(line.split()[1])
            s += '*' * n
        elif line.startswith('SHRINK '):
            n = int(line.split()[1])
            if n >= len(s):
                s = ''
            else:
                s = s[:-n] if n > 0 else s
        elif line.startswith('PUT '):
            parts = line.split(' ', 2)
            i = int(parts[1])
            c = parts[2][0] if len(parts) > 2 and parts[2] else ' '
            s = s[:i - 1] + c + s[i:]


if __name__ == '__main__':
    main()
