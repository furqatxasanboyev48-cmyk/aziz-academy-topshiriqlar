a = list(map(int, input().split()))
count = 0
cand = None
for x in a:
    if count == 0:
        cand = x 
    count += 1 if x == cand else -1
print(cand)