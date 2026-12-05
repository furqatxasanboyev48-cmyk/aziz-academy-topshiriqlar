import math
try:
    n = int(input())
    if n < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    print(math.prod(x for x in range(1, n + 1)))