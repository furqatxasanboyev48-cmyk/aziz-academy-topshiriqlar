s = input()
stack = list(s)
res = ''
while stack:
    res += stack.pop()
print(res)