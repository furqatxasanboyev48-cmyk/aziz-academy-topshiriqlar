s = input()
d = {}
for c in s:
    d[c] = d.get(c, 0) + 1
ans = 'yoq'
for c in s:
    if d[c] == 1:
        ans = c 
        break
print(ans)