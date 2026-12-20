stack = []
for x in input().split():
    if x == 'U':
        if stack:
            stack.pop()
    else:
        stack.append(x)
print(*stack)