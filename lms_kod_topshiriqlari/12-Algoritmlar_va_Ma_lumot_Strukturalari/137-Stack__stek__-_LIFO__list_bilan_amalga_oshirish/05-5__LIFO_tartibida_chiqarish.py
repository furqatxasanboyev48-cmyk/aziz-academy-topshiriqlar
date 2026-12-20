stack = input().split()
res = []
while stack:
    res.append(stack.pop())
print(*res)