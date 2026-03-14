import sys
sys.setrecursionlimit(20000)
f = open('input.txt')
g = {}
for line in f:
    if not line.strip():
        continue
    parts = line.strip().split(': ')
    g[parts[0]] = parts[1].split() if len(parts) > 1 else []
memo = {}
def dfs(cur, tgt):
    if cur == tgt:
        return 1
    if (cur, tgt) in memo:
        return memo[(cur, tgt)]
    if cur not in g:
        return 0
    memo[(cur, tgt)] = sum(dfs(ne, tgt) for ne in g[cur])
    return memo[(cur, tgt)]
a = dfs('svr', 'dac') * dfs('dac', 'fft') * dfs('fft', 'out')
b = dfs('svr', 'fft') * dfs('fft', 'dac') * dfs('dac', 'out')
print(a + b)