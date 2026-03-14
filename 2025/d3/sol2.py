f = open('input.txt')
lines = f.read().splitlines()
ans = 0
K = 12
for line in lines:
    d = [c for c in line if c.isdigit()]
    if len(d) < K:
        continue
    rem = len(d) - K
    st = []
    for c in d:
        while rem > 0 and st and st[-1] < c:
            st.pop()
            rem -= 1
        st.append(c)
    ans += int(''.join(st[:K]))
print(ans)