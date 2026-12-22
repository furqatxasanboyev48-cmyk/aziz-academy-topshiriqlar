parts = input().split()
d = {}
for i in range(0, len(parts), 2):
    d[parts[i]] = parts[i + 1]
key = input()
print('Ha' if key in d else 'Yoq')