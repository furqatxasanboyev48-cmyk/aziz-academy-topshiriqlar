from itertools import islice
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
    start = int(input())
    stop = int(input())
    if not (0 <= start <= stop <= n):
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in islice(iter(nums), start, stop)]
    print(" ".join(vals) if vals else "NONE")