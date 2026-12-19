a = list(map(int, input().split()))
print(*sorted(a, key=abs))