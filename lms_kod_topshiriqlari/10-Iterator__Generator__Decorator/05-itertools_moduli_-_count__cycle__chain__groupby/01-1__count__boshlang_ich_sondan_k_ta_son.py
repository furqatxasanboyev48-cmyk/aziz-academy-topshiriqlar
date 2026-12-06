from itertools import count, islice
try:
    start = int(input())
    step = int(input())
    k = int(input())
    if k < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in islice(count(start, step), k)]
    print(" ".join(vals) if vals else "NONE")