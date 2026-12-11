import re
import sys


def main():
    lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
    if not lines:
        return

    dims = re.findall(r'\d+', lines[0])
    if len(dims) < 2:
        return
    rows, cols = int(dims[0]), int(dims[1])

    grid = []
    for i in range(1, rows + 1):
        row_tokens = lines[i].split()
        grid.append(row_tokens)

    commands = []
    for line in lines[rows + 1 :]:
        commands.extend(line.split())

    r, c = 0, 0
    energy = 0
    dead = False

    def process_cell(is_start=False):
        nonlocal r, c, energy, dead
        visited_jumps = set()
        while True:
            cell = grid[r][c]
            if cell == 'N':
                return
            elif cell.startswith('E(') and cell.endswith(')'):
                val = int(cell[2:-1])
                energy += val
                if energy <= 0:
                    print(f"Frog died! Energy {energy}!")
                    dead = True
                else:
                    print(f"Energy {energy}!")
                return
            elif cell == 'C':
                print(f"Frog hunted by crocodile :-/! Energy {energy}!")
                dead = True
                return
            elif cell.startswith('J(') and cell.endswith(')'):
                parts = cell[2:-1].split(',')
                tr = int(parts[0].strip())
                tc = int(parts[1].strip())
                if tr < 0 or tr >= rows or tc < 0 or tc >= cols:
                    print("Impossible place!")
                    return
                if (r, c) in visited_jumps:
                    return
                visited_jumps.add((r, c))
                print(f"Jump to ({tr},{tc})")
                r, c = tr, tc
            else:
                return

    # Check if starting cell (0,0) has an effect (e.g., E or J or C)
    if grid[0][0] != 'N':
        process_cell(is_start=True)

    moves = {
        'Up': (-1, 0),
        'Down': (1, 0),
        'Left': (0, -1),
        'Right': (0, 1),
    }

    for cmd in commands:
        if dead:
            break
        if cmd == 'Finish':
            print(f"Energy {energy}!")
            break
        elif cmd == 'Location':
            print(f"Location ({r},{c})")
        elif cmd in moves:
            dr, dc = moves[cmd]
            nr, nc = r + dr, c + dc
            if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                print("Impossible place!")
            else:
                r, c = nr, nc
                process_cell()


if __name__ == '__main__':
    main()
