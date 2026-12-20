a = list(map(int, input().split()))
x = int(input())
q = 0
for v in a:
    q += 1
    if v == x:
        break
print(q)