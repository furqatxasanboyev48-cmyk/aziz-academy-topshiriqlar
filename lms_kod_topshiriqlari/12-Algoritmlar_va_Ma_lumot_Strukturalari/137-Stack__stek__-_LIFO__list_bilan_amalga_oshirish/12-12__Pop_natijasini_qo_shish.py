stack = list(map(int, input().split()))
total = 0
while stack:
    total += stack.pop()
print(total)