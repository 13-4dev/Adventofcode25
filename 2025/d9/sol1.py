from itertools import combinations
f = open('input.txt')
pts = []
for line in f:
    line = line.strip()
    if not line:
        continue
    try:
        parts = line.split(',')
        if len(parts) == 2:
            pts.append((int(parts[0]), int(parts[1])))
    except:
        pass
mx = 0
for p1, p2 in combinations(pts, 2):
    mx = max(mx, (abs(p1[0]-p2[0])+1) * (abs(p1[1]-p2[1])+1))
print(mx)