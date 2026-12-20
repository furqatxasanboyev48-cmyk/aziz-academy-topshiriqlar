a = list(map(int, input().split()))
x = int(input())
res = [v for v in a if v > x]
print(res[0] if res else 'yoq')