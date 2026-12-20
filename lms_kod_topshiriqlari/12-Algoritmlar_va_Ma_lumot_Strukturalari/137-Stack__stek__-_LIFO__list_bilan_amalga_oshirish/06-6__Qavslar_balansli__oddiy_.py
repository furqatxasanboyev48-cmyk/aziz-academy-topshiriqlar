s = input()
stack = []
ok = True
for c in s:
    if c == '(':
        stack.append(c)
    elif c == ')':
        if stack:
            stack.pop()
        else:
            ok = False
            break
if ok and not stack:
    print('Ha')
else:
    print('Yoq')