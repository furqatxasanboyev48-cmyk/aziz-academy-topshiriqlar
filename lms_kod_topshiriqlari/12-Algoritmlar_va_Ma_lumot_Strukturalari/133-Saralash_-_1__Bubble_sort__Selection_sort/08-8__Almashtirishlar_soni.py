a = list(map(int, input().split()))
n = len(a)
c = 0
for i in range(n):
    for j in range(n - 1 - i):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]
            c += 1
print(c)