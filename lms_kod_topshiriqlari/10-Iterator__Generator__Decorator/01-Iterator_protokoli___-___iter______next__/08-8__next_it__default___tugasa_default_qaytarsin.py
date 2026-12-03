try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    it = iter(nums)
    print(" ".join(str(next(it, "END")) for _ in range(5)))
    