a = sorted(map(int, input().split()))
print(*[f'{x}({x*x})' for x in a])