parts = input().split()
d = {}
for i in range(0, len(parts), 2):
    d[parts[i + 1]] = parts[i]
print(*sorted(d.keys()))