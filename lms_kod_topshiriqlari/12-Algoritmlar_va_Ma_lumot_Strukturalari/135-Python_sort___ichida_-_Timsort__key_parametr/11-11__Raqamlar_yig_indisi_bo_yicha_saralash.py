a = input().split()
print(*sorted(a, key=lambda s: sum(int(c) for c in s)))