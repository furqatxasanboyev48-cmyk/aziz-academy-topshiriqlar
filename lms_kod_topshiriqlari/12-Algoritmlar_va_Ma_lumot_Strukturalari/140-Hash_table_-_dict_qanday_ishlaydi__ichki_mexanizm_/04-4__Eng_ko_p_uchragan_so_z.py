words = input().split()
d = {}
for w in words:
    d[w] = d.get(w, 0) + 1
best = words[0]
for w in words:
    if d[w] > d[best]:
        best = w 
print(best)