a = list(map(int, input().split()))
n = len(a)
for i in range(n):
    mn = i 
    for j in range(i + 1, n):
        if a[j] < a[mn]:
            mn = j 
    a[i], a[mn] = a[mn], a[i]
print(*a)