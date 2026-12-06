from itertools import cycle, islice
try:
    pattern = input().strip()
    if not pattern:
        raise ValueError
    k = int(input())
    if k < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if k == 0:
        print("NONE")
    else:
        print(" ".join(islice(cycle(pattern), k)))