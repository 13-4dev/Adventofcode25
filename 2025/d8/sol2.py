f = open('input.txt')
pts = [list(map(int, line.split(','))) for line in f.read().strip().split('\n') if line.strip()]
n = len(pts)
edges = []
for i in range(n):
    for j in range(i + 1, n):
        d = (pts[i][0]-pts[j][0])**2 + (pts[i][1]-pts[j][1])**2 + (pts[i][2]-pts[j][2])**2
        edges.append((d, i, j))
edges.sort()
p = list(range(n))
comps = n
def find(i):
    if p[i] != i:
        p[i] = find(p[i])
    return p[i]
for _, u, v in edges:
    u, v = find(u), find(v)
    if u != v:
        p[u] = v
        comps -= 1
        if comps == 1:
            print(pts[u][0] * pts[v][0])
            break