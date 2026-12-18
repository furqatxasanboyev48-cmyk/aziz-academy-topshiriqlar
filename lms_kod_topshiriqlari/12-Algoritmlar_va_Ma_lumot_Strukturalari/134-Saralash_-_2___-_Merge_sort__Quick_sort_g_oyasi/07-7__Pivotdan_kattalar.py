a = list(map(int, input().split()))
pivot = a[-1]
katta = [x for x in a[:-1] if x >= pivot]
print(*katta)