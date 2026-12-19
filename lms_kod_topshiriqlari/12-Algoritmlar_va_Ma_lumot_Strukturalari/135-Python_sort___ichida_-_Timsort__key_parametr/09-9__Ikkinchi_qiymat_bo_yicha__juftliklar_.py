items = [p.split(':') for p in input().split()]
items.sort(key=lambda x: int(x[1]))
print(*[x[0] for x in items])