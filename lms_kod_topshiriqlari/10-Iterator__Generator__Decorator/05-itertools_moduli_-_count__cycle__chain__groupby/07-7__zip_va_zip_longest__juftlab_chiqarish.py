from itertools import zip_longest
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
    if not a and not b:
        print("NONE")
    else:
        print("ZIP:" + " ".join("({},{})".format(x, y) for x, y in zip(a, b)))
        print("LONG:" + " ".join("({},{})".format(x, y) for x, y in zip_longest(a, b, fillvalue="-")))
    