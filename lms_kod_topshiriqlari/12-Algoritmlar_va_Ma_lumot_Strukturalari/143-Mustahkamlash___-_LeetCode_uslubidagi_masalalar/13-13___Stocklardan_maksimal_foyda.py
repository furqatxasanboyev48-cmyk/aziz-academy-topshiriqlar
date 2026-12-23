a = list(map(int, input().split()))
min_p = a[0]
best = 0
for p in a:
    if p < min_p:
        min_p = p 
    best = max(best, p - min_p)
print(best)