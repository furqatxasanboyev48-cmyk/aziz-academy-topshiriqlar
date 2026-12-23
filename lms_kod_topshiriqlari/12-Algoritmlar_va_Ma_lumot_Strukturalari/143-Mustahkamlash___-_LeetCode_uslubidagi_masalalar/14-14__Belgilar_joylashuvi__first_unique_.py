s = input()
d = {}
for c in s:
    d[c] = d.get(c,0) + 1
ans = -1
for i, c in enumerate(s):
    if d[c] == 1:
        ans = i 
        break
print(ans)