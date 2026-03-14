f = open('input.txt')
s = f.read().strip()
parts = s.split('\n\n')
ranges = [tuple(map(int, line.split('-'))) for line in parts[0].split('\n')]
ans = 0
for line in parts[1].split('\n'):
    if not line:
        continue
    val = int(line)
    for start, end in ranges:
        if start <= val <= end:
            ans += 1
            break
print(ans)