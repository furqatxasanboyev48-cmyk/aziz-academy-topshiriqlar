from itertools import chain, repeat
try:
    header = input().strip()
    if not header:
        raise ValueError
    n = int(input())
    if n < 0:
        raise ValueError
    items = []
    for _ in range(n):
        s = input().strip()
        if not s:
            raise ValueError
        items.append(s)
except ValueError:
    print("BAD")
else:
    print(" ".join(chain(repeat(header, 2), items)))