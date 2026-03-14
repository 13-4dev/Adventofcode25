import collections

def solve():
    try:
        with open('input.txt', 'r') as f:
            grid = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return

    rows = len(grid)
    cols = len(grid[0])
    
    start_pos = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'S':
                start_pos = (r, c)
                break
        if start_pos:
            break
            
    if not start_pos:
        print(0)
        return

    queue = collections.deque([start_pos])
    seen = {start_pos}
    splitters_hit = set()

    while queue:
        r, c = queue.popleft()

        if not (0 <= r < rows and 0 <= c < cols):
            continue

        char = grid[r][c]

        if char == '^':
            splitters_hit.add((r, c))
            next_positions = [(r, c - 1), (r, c + 1)]
            for nr, nc in next_positions:
                if 0 <= nr < rows and 0 <= nc < cols:
                    if (nr, nc) not in seen:
                        seen.add((nr, nc))
                        queue.append((nr, nc))
        else:
            nr, nc = r + 1, c
            if 0 <= nr < rows and 0 <= nc < cols:
                if (nr, nc) not in seen:
                    seen.add((nr, nc))
                    queue.append((nr, nc))

    print(len(splitters_hit))

if __name__ == '__main__':
    solve()