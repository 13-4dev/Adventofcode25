def solve():
    with open('input.txt', 'r') as f:
        lines = f.read().strip().split('\n')

    points = []
    for line in lines:
        points.append(list(map(int, line.split(','))))

    n = len(points)
    edges = []

    for i in range(n):
        for j in range(i + 1, n):
            p1 = points[i]
            p2 = points[j]
            dist_sq = (p1[0]-p2[0])**2 + (p1[1]-p2[1])**2 + (p1[2]-p2[2])**2
            edges.append((dist_sq, i, j))

    edges.sort(key=lambda x: x[0])

    parent = list(range(n))
    size = [1] * n

    def find(i):
        path = []
        while parent[i] != i:
            path.append(i)
            i = parent[i]
        for node in path:
            parent[node] = i
        return i

    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:
            if size[root_i] < size[root_j]:
                root_i, root_j = root_j, root_i
            parent[root_j] = root_i
            size[root_i] += size[root_j]
            return True
        return False

    limit = min(len(edges), 1000)
    for k in range(limit):
        _, u, v = edges[k]
        union(u, v)

    component_sizes = []
    seen_roots = set()
    for i in range(n):
        root = find(i)
        if root not in seen_roots:
            component_sizes.append(size[root])
            seen_roots.add(root)

    component_sizes.sort(reverse=True)
    
    result = 1
    for k in range(min(3, len(component_sizes))):
        result *= component_sizes[k]

    print(result)

if __name__ == '__main__':
    solve()