parts = input().split()
d = {}
for i in range(0, len(parts), 2):
    d[parts[i]] = int(parts[i + 1])
print(sum(d.values()))