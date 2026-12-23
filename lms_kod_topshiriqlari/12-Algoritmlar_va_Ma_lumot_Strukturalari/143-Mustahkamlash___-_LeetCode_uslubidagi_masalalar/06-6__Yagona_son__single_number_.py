a = list(map(int, input().split()))
res = 0
for x in a:
    res ^= x 
print(res)