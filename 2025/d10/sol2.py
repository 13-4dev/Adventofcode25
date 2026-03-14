import re
from fractions import Fraction
from itertools import combinations, product
from math import floor, ceil

def solve():
    try:
        with open('input.txt', 'r') as f:
            data = f.read().strip().splitlines()
    except FileNotFoundError:
        print("Error: input.txt not found")
        return

    total_presses = 0
    
    solved_count = 0

    for line_idx, line in enumerate(data):
        if not line: continue
        
        target_match = re.search(r'\{([\d,\s]+)\}', line)
        if not target_match: continue
        targets = [int(x) for x in target_match.group(1).replace(',', ' ').split()]
        n_equations = len(targets)
        
        btn_strs = re.findall(r'\(([\d,\s]+)\)', line)
        n_vars = len(btn_strs)
        
        matrix = [[Fraction(0) for _ in range(n_vars + 1)] for _ in range(n_equations)]
        
        for col_idx, b_str in enumerate(btn_strs):
            affected_indices = [int(x) for x in b_str.replace(',', ' ').split()]
            for row_idx in affected_indices:
                if row_idx < n_equations:
                    matrix[row_idx][col_idx] = Fraction(1)
        
        for i in range(n_equations):
            matrix[i][n_vars] = Fraction(targets[i])

        pivot_row = 0
        pivots = {}
        free_cols = []
        
        for col in range(n_vars):
            if pivot_row >= n_equations:
                free_cols.append(col)
                continue
            
            pivot = -1
            for r in range(pivot_row, n_equations):
                if matrix[r][col] != 0:
                    pivot = r
                    break
            
            if pivot != -1:
                matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
                
                div = matrix[pivot_row][col]
                for c in range(col, n_vars + 1):
                    matrix[pivot_row][c] /= div
                
                for r in range(n_equations):
                    if r != pivot_row and matrix[r][col] != 0:
                        factor = matrix[r][col]
                        for c in range(col, n_vars + 1):
                            matrix[r][c] -= factor * matrix[pivot_row][c]
                
                pivots[col] = pivot_row
                pivot_row += 1
            else:
                free_cols.append(col)
        
        possible = True
        for r in range(pivot_row, n_equations):
            if matrix[r][n_vars] != 0:
                possible = False
                break
        if not possible:
            continue

        basis_exprs = []
        for p_col, p_row in pivots.items():
            coeffs = {fc: matrix[p_row][fc] for fc in free_cols if matrix[p_row][fc] != 0}
            basis_exprs.append({
                'id': p_col,
                'const': matrix[p_row][n_vars],
                'coeffs': coeffs
            })

        n_free = len(free_cols)
        min_machine_presses = float('inf')

        def get_cost(free_values):
            current_sum = 0
            
            x_vals = {}
            for i, fc in enumerate(free_cols):
                val = free_values[i]
                if val < 0: return float('inf')
                x_vals[fc] = val
                current_sum += val
            
            for be in basis_exprs:
                val = be['const']
                for fc, coeff in be['coeffs'].items():
                    val -= coeff * x_vals[fc]
                
                if val < 0 or val.denominator != 1:
                    return float('inf')
                current_sum += int(val)
                
            return current_sum

        if n_free == 0:
            cost = get_cost(())
            if cost != float('inf'):
                min_machine_presses = cost
        else:
    
            planes = []
            for i in range(n_free):
                row = [Fraction(0)] * n_free
                row[i] = Fraction(1)
                planes.append((row, Fraction(0)))
            
            for be in basis_exprs:
                row = [Fraction(0)] * n_free
                all_zeros = True
                for i, fc in enumerate(free_cols):
                    if fc in be['coeffs']:
                        row[i] = be['coeffs'][fc]
                        all_zeros = False
                if not all_zeros:
                    planes.append((row, be['const']))

            candidate_points = set()
            candidate_points.add(tuple([Fraction(0)] * n_free))

            if len(planes) >= n_free:
                for plane_subset in combinations(planes, n_free):
                    m_sub = [p[0] for p in plane_subset]
                    k_sub = [p[1] for p in plane_subset]
       
                    aug = [row[:] + [k_sub[i]] for i, row in enumerate(m_sub)]
                    
                    valid_sub = True
                    for i in range(n_free):
                        pivot = -1
                        for r in range(i, n_free):
                            if aug[r][i] != 0:
                                pivot = r
                                break
                        if pivot == -1:
                            valid_sub = False; break
                        
                        aug[i], aug[pivot] = aug[pivot], aug[i]
                        div = aug[i][i]
                        for c in range(i, n_free + 1): aug[i][c] /= div
                        
                        for r in range(n_free):
                            if r != i and aug[r][i] != 0:
                                f = aug[r][i]
                                for c in range(i, n_free + 1): aug[r][c] -= f * aug[i][c]
                    
                    if valid_sub:
                        pt = tuple(aug[r][n_free] for r in range(n_free))
                        candidate_points.add(pt)

            checked_ints = set()
            
            for pt in candidate_points:
                ranges = []
   
                for val in pt:
                    v_float = float(val)
                    base = floor(v_float)
                    ranges.append(range(base - 2, base + 4))
                
                for p in product(*ranges):
                    if p in checked_ints: continue
                    checked_ints.add(p)
                    
                    cost = get_cost(p)
                    if cost < min_machine_presses:
                        min_machine_presses = cost

        if min_machine_presses != float('inf'):
            total_presses += min_machine_presses
            solved_count += 1

    print(total_presses)

if __name__ == '__main__':
    solve()