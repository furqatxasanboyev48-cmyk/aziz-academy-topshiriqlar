n = int(input())
d = {}
for _ in range(n):
    parts = input().split()
    d[parts[0]]  = parts[1]
key = input()
val = d.get(key)
try:
    num = int(val)
    print(num * 2)
except ValueError:
    print("ValueError")
except TypeError:
    print("TypeError")