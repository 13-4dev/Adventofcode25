import re
from itertools import product

def solve():
    try:
        with open('input.txt', 'r') as f:
            data = f.read().strip().splitlines()
    except FileNotFoundError:
        print("Error: input.txt not found")
        return

    total_presses = 0

    for line in data:
        if not line: continue
        
        diag_match = re.search(r'\[([.#]+)\]', line)
        if not diag_match: continue
        target_str = diag_match.group(1)
        n_lights = len(target_str)
        target = [1 if c == '#' else 0 for c in target_str]
        
        btn_strs = re.findall(r'\(([\d,\s]+)\)', line)
        n_buttons = len(btn_strs)
        
        buttons = []
        for b in btn_strs:
            col = [0] * n_lights
            indices = [int(x) for x in b.replace(',', ' ').split()]
            for idx in indices:
                if 0 <= idx < n_lights:
                    col[idx] = 1
            buttons.append(col)
            
        M = []
        for r in range(n_lights):
            row = [buttons[c][r] for c in range(n_buttons)] + [target[r]]
            M.append(row)
            
        pivot_row = 0
        pivots = {}
        free_cols = []
        rows = n_lights
        cols = n_buttons
        
        for c in range(cols):
            pivot_r = -1
            for r in range(pivot_row, rows):
                if M[r][c] == 1:
                    pivot_r = r
                    break
            
            if pivot_r != -1:
                M[pivot_row], M[pivot_r] = M[pivot_r], M[pivot_row]
                for r in range(pivot_row + 1, rows):
                    if M[r][c] == 1:
                        for k in range(c, cols + 1):
                            M[r][k] ^= M[pivot_row][k]
                pivots[c] = pivot_row
                pivot_row += 1
            else:
                free_cols.append(c)
                
        sorted_pivots = sorted(pivots.items(), key=lambda x: x[1], reverse=True)
        for c, r in sorted_pivots:
            for r_above in range(r):
                if M[r_above][c] == 1:
                    for k in range(c, cols + 1):
                        M[r_above][k] ^= M[r][k]

        possible = True
        for r in range(pivot_row, rows):
            if M[r][cols] == 1:
                possible = False
                break
        
        if not possible:
            continue
            
        min_w = float('inf')
        
        for free_vals in product([0, 1], repeat=len(free_cols)):
            x = [0] * cols
            current_w = 0
            
            for i, idx in enumerate(free_cols):
                x[idx] = free_vals[i]
                current_w += free_vals[i]
            
            for c, r in sorted_pivots:
                val = M[r][cols]
                for k in range(c + 1, cols):
                    if M[r][k] == 1:
                        val ^= x[k]
                x[c] = val
                current_w += val
                
            if current_w < min_w:
                min_w = current_w
                
        if min_w != float('inf'):
            total_presses += min_w

    print(total_presses)

if __name__ == '__main__':
    solve()