try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    it = iter(nums)
    vals = []
    while True:
        try:
            x = next(it)
        except StopIteration:
            break
        if x % 2 == 0:
            vals.append(str(x * x))
    print(" ".join(vals) if vals else "NONE")