a = list(map(int, input().split()))
x = int(input())
print(sum(1 for v in a if v < x))