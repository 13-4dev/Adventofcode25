f = open('input.txt')
g = [list(line.strip()) for line in f]
R, C = len(g), len(g[0])
d = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
ans = 0
while True:
    rm = []
    for r in range(R):
        for c in range(C):
            if g[r][c] != '@':
                continue
            cnt = 0
            for dr, dc in d:
                nr, nc = r + dr, c + dc
                if 0 <= nr < R and 0 <= nc < C and g[nr][nc] == '@':
                    cnt += 1
                    if cnt >= 4:
                        break
            if cnt < 4:
                rm.append((r, c))
    if not rm:
        break
    ans += len(rm)
    for r, c in rm:
        g[r][c] = '.'
print(ans)