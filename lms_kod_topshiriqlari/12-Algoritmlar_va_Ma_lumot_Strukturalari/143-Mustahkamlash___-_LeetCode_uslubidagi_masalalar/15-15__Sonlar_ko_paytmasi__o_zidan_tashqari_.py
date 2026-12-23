a = list(map(int, input().split()))
total = 1
for x in a:
    total *= x 
res = [total // x for x in a]
print(*res)