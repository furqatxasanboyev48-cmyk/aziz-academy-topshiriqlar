a = input().split()
print(*sorted(a, key=lambda s: s[-1]))