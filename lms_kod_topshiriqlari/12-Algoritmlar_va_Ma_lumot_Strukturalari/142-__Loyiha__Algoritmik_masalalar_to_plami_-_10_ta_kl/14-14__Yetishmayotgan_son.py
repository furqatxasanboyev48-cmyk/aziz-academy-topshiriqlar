a = list(map(int, input().split()))
n = len(a)
print(n * (n + 1) // 2 - sum(a))