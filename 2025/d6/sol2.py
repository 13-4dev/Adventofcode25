f = open('input.txt')
lines = [line.rstrip('\n') for line in f]
max_len = max(len(l) for l in lines)
g = [l.ljust(max_len) for l in lines]
R, C = len(g), max_len
blocks = []
cur = []
for c in range(C):
    empty = all(g[r][c] == ' ' for r in range(R))
    if not empty:
        cur.append(c)
    elif cur:
        blocks.append(cur)
        cur = []
if cur:
    blocks.append(cur)
ans = 0
for cols in blocks:
    nums = []
    op = None
    for c in reversed(cols):
        chars = []
        for r in range(R):
            ch = g[r][c]
            if ch.isdigit():
                chars.append(ch)
            elif ch in '+*':
                op = ch
        if chars:
            nums.append(int(''.join(chars)))
    if op == '+':
        ans += sum(nums)
    elif op == '*':
        p = 1
        for n in nums:
            p *= n
        ans += p
print(ans)