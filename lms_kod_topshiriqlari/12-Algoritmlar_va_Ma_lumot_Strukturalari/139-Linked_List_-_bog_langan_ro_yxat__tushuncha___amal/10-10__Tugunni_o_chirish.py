a = input().split()
x = input()
if x in a:
    a.remove(x)
print(*a)