import sys
sys.setrecursionlimit(20000)
f = open('input.txt')
g = [line.strip() for line in f if line.strip()]
R, C = len(g), len(g[0])
sr, sc = next((r, c) for r in range(R) for c in range(C) if g[r][c] == 'S')
memo = {}
def dfs(r, c):
    if (r, c) in memo:
        return memo[(r, c)]
    if r >= R or c < 0 or c >= C:
        return 1
    if g[r][c] == '^':
        res = dfs(r + 1, c - 1) + dfs(r + 1, c + 1)
    else:
        res = dfs(r + 1, c)
    memo[(r, c)] = res
    return res
print(dfs(sr, sc))