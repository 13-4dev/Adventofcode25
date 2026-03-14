def solve():
    with open('input.txt', 'r') as f:
        content = f.read().strip()
    
    pos = 50
    ans = 0

    for line in content.split():
        if not line.strip(): 
            continue
            
        direction = line[0]
        val = int(line[1:])
        
        step = 1 if direction == 'R' else -1
        
        for _ in range(val):
            pos = (pos + step) % 100
            if pos == 0:
                ans += 1

    print(ans)

if __name__ == '__main__':
    solve()