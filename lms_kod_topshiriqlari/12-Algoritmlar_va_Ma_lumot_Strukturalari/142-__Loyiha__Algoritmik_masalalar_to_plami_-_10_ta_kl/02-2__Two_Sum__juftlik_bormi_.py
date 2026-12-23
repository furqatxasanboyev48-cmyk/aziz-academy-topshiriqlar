a = list(map(int, input().split()))
t = int(input())
seen = set()
found = False
for x in a:
    if t - x in seen:
        found = True
        break
    seen.add(x)
print('Ha' if found else 'Yoq')