from itertools import accumulate
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in accumulate(nums)]
    print(" ".join(vals) if vals else "NONE")