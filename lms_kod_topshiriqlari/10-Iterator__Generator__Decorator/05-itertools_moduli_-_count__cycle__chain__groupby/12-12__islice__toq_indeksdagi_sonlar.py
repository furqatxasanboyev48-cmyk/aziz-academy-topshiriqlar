from itertools import islice
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in islice(nums, 1, None, 2)]
    print(" ".join(vals) if vals else "NONE")