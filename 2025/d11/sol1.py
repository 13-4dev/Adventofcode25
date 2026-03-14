import sys
sys.setrecursionlimit(10000)
f = open('input.txt')
g = {}
for line in f:
    if not line.strip():
        continue
    parts = line.strip().split(': ')
    g[parts[0]] = parts[1].split() if len(parts) > 1 else []
memo = {}
def dfs(n):
    if n == 'out':
        return 1
    if n in memo:
        return memo[n]
    if n not in g:
        return 0
    memo[n] = sum(dfs(ne) for ne in g[n])
    return memo[n]
print(dfs('you'))