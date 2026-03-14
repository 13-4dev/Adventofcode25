f = open('input.txt')
s = f.read().strip().replace('\n', '').replace(' ', '')
ranges = s.split(',')
ans = 0
for r in ranges:
    start, end = map(int, r.split('-'))
    for num in range(start, end + 1):
        s = str(num)
        n = len(s)
        for sub in range(1, n // 2 + 1):
            if n % sub == 0 and s[:sub] * (n // sub) == s:
                ans += num
                break
print(ans)