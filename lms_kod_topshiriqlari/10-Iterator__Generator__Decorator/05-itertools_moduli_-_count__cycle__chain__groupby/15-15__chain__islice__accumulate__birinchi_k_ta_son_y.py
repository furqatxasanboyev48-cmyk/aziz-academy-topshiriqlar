from itertools import accumulate, chain, islice
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums1 = [int(input()) for _ in range(n)]
    m = int(input())
    if m < 0:
        raise ValueError
    nums2 = [int(input()) for _ in range(m)]
    k = int(input())
    if k < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if k == 0:
        print(0)
    elif k > n + m:
        print("NONE")
    else:
        last = None
        for v in accumulate(islice(chain(nums1, nums2), k)):
            last = v 
        print(last)
        