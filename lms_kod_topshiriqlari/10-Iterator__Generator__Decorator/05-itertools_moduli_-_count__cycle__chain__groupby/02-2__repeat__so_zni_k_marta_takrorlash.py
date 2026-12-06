from itertools import repeat
try:
    s = input().strip()
    if not s:
        raise ValueError
    k = int(input())
    if k < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = list(repeat(s, k))
    print(" ".join(vals) if vals else "NONE")