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
n = len(pts)
edges = [(pts[i], pts[(i+1)%n]) for i in range(n)]
mx = 0
for i in range(n):
    for j in range(i+1, n):
        p1, p2 = pts[i], pts[j]
        x1, x2 = min(p1[0], p2[0]), max(p1[0], p2[0])
        y1, y2 = min(p1[1], p2[1]), max(p1[1], p2[1])
        area = (x2-x1+1) * (y2-y1+1)
        if area <= mx:
            continue
        bad = False
        for ea, eb in edges:
            ex1, ex2 = min(ea[0], eb[0]), max(ea[0], eb[0])
            ey1, ey2 = min(ea[1], eb[1]), max(ea[1], eb[1])
            if ex1 == ex2 and x1 < ex1 < x2:
                if max(y1, ey1) < min(y2, ey2):
                    bad = True
                    break
            elif ey1 == ey2 and y1 < ey1 < y2:
                if max(x1, ex1) < min(x2, ex2):
                    bad = True
                    break
        if bad:
            continue
        cx, cy = x1 + 0.5, y1 + 0.5
        inside = False
        for ea, eb in edges:
            if ea[0] == eb[0] and min(ea[1], eb[1]) < cy < max(ea[1], eb[1]) and ea[0] > cx:
                inside = not inside
        if inside:
            mx = area
print(mx)