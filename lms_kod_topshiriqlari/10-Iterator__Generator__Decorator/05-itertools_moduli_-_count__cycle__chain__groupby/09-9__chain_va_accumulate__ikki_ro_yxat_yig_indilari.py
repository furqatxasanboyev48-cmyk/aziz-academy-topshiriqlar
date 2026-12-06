from itertools import accumulate, chain
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums1 = [int(input()) for _ in range(n)]
    m = int(input())
    if m < 0:
        raise ValueError
    nums2 = [int(input()) for _ in range(m)]
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in accumulate(chain(nums1, nums2))]
    print(" ".join(vals) if vals else "NONE")