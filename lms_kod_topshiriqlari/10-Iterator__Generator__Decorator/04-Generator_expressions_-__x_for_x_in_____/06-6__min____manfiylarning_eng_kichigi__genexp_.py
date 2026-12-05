try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    m = min((x for x in nums if x < 0), default=None)
    print(m if m is not None else "NONE")