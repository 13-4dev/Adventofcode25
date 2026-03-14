def solve():
    with open('input.txt', 'r') as f:
        lines = [line.strip('\n') for line in f]

    if not lines:
        print(0)
        return

    max_len = max(len(line) for line in lines)
    grid = [line.ljust(max_len) for line in lines]
    rows = len(grid)
    cols = max_len

    problems = []
    current_block = []

    for c in range(cols):
        is_empty = True
        for r in range(rows):
            if grid[r][c] != ' ':
                is_empty = False
                break
        
        if not is_empty:
            current_block.append(c)
        elif current_block:
            problems.append(current_block)
            current_block = []
    
    if current_block:
        problems.append(current_block)

    grand_total = 0

    for col_indices in problems:
        numbers = []
        operator = None
        
        for r in range(rows):
            row_str = "".join(grid[r][c] for c in col_indices).strip()
            if not row_str:
                continue
            
            if '+' in row_str:
                operator = '+'
            elif '*' in row_str:
                operator = '*'
            else:
                try:
                    numbers.append(int(row_str))
                except ValueError:
                    pass

        if operator == '+':
            val = sum(numbers)
        elif operator == '*':
            val = 1
            for n in numbers:
                val *= n
        else:
            val = 0
        
        grand_total += val

    print(grand_total)

if __name__ == '__main__':
    solve()