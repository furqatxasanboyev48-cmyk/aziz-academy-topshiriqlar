a = list(map(int, input().split()))
seen = set()
ans = 'yoq'
for v in a:
    if v in seen:
        ans = v 
        break
    seen.add(v)
print(ans)
