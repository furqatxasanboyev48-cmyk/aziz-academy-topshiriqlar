from itertools import chain
try:
    n = int(input())
    if n < 0:
        raise ValueError
    a = []
    for _ in range(n):
        s = input().strip()
        if not s:
            raise ValueError
        a.append(s)
    m = int(input())
    if m < 0:
        raise ValueError
    b = []
    for _ in range(m):
        s = input().strip()
        if not s:
            raise ValueError
        b.append(s)
except ValueError:
    print("BAD")
else:
    vals = list(chain(a, b))
    print(" ".join(vals) if vals else "NONE")