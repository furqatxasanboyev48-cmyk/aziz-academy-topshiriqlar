def window(nums, k):
    for i in range(len(nums) - k + 1):
        yield tuple(nums[i:i + k])
def fmt(t):
    if len(t) == 1:
        return "({},)".format(t[0])
    return "(" + ",".join(str(v) for v in t) + ")"
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
    k = int(input())
    if k <= 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if k > n:
        print("NONE")
    else:
        print(" ".join(fmt(t) for t in window(nums, k)))