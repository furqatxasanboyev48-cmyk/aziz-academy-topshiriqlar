a = list(map(int, input().split()))
juft = sorted(x for x in a if x % 2 == 0)
toq = sorted(x for x in a if x % 2 == 1)
print(*juft + toq)