def unique_seq(nums):
    prev = object()
    for x in nums:
        if x != prev:
            yield x 
            prev = x 
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in unique_seq(nums)]
    print(" ".join(vals) if vals else "NONE")
        