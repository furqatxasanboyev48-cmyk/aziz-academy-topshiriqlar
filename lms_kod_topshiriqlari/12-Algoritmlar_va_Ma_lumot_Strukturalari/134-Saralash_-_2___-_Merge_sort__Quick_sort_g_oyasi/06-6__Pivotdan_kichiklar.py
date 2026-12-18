a = list(map(int, input().split()))
pivot = a[-1]
kichik = [x for x in a[:-1] if x < pivot]
print(*kichik)