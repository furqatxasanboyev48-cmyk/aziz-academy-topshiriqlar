def merge(a, b):
    i = 0
    while i < len(a) or i < len(b):
        if i < len(a):
            yield a[i]
        if i < len(b):
            yield b[i]
        i += 1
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
    vals = list(merge(a, b))
    print(" ".join(vals) if vals else "NONE")