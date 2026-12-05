def chunk_sum(nums, k):
    for i in range(0, len(nums), k):
        yield sum(nums[i:i + k])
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
    if n == 0:
        print("NONE")
    else:
        print(" ".join(str(x) for x in chunk_sum(nums, k)))
        