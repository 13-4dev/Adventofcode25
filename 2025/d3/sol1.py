f = open('input.txt')
lines = f.read().splitlines()
ans = 0
for line in lines:
    d = [int(c) for c in line if c.isdigit()]
    if len(d) < 2:
        continue
    n = len(d)
    suf = [0] * n
    suf[-1] = d[-1]
    for i in range(n - 2, -1, -1):
        suf[i] = max(d[i], suf[i+1])
    mx = 0
    for i in range(n - 1):
        mx = max(mx, d[i] * 10 + suf[i+1])
    ans += mx
print(ans)