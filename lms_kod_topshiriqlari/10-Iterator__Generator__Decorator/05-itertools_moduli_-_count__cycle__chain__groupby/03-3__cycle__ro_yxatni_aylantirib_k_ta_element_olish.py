from itertools import cycle, islice
try:
    n = int(input())
    if n < 0:
        raise ValueError
    items = []
    for _ in range(n):
        s = input().strip()
        if not s:
            raise ValueError
        items.append(s)
    k = int(input())
    if k < 0:
        raise ValueError
    if n == 0 and k > 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if k == 0:
        print("NONE")
    else:
        print(" ".join(islice(cycle(items), k)))
