f = open('input.txt')
s = f.read().strip().replace('\n', '').replace(' ', '')
ranges = s.split(',')
ans = 0
for r in ranges:
    start, end = map(int, r.split('-'))
    for num in range(start, end + 1):
        s = str(num)
        if len(s) % 2 == 0 and s[:len(s)//2] == s[len(s)//2:]:
            ans += num
print(ans)