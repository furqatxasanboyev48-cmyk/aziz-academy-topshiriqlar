a = list(map(int, input().split()))
x = int(input())
res = [i for i, v in enumerate(a) if v == x]
print(*res)