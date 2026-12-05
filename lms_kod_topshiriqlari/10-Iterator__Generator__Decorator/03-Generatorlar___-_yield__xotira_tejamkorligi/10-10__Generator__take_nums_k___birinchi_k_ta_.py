def take(nums, k):
    for i, x in enumerate(nums):
        if i >= k:
            break
        yield x 
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
    k = int(input())
    if k < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in take(nums, k)]
    print(" ".join(vals) if vals else "NONE")