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
    if k == 0:
        print("NONE")
    else:
        it = count(start, step)
        print(" ".join(str(x) for x in islice(it, k)))