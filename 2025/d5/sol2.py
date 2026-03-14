f = open('input.txt')
s = f.read().strip()
ranges = [list(map(int, line.split('-'))) for line in s.split('\n\n')[0].split('\n')]
ranges.sort()
m = []
cs, ce = ranges[0]
for s, e in ranges[1:]:
    if s <= ce:
        ce = max(ce, e)
    else:
        m.append((cs, ce))
        cs, ce = s, e
m.append((cs, ce))
print(sum(e - s + 1 for s, e in m))