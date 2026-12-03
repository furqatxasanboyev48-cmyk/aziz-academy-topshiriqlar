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
    for _ in range(3):
        try:
            vals.append(str(next(it)))
        except StopIteration:
            vals.append("STOP")
            break
    print(" ".join(vals))