from itertools import accumulate
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    if not nums:
        print("NONE")
    else:
        print(max(accumulate(nums)))