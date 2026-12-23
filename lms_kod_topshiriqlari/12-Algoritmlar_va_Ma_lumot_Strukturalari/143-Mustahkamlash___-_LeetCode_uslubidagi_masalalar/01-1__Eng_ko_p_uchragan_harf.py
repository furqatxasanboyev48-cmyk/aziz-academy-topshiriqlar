s = input()
d = {}
for c in s:
    d[c] = d.get(c, 0) + 1
best = s[0]
for c in s:
    if d[c] > d[best]:
        best = c 
print(best)