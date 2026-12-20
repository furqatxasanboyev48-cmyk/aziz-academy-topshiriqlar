s = input()
pairs = {')': '(', ']': '[', '}': '{'}
stack = []
ok = True
for c in s:
    if c in '([{':
        stack.append(c)
    elif c in ')]}':
        if stack and stack[-1] == pairs[c]:
            stack.pop()
        else:
            ok = False
            break
print('Ha' if ok and not stack else 'Yoq')