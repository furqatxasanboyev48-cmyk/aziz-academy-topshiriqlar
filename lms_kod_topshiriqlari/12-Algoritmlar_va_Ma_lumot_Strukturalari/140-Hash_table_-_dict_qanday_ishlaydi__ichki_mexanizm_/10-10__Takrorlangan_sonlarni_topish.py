a = input().split()
d = {}
for x in a:
    d[x] = d.get(x, 0) + 1
res = []
for x in d:
    if d[x] > 1:
        res.append(x)
print(*res)