try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    print("NEG" if any(x < 0 for x in nums) else "NONNEG")