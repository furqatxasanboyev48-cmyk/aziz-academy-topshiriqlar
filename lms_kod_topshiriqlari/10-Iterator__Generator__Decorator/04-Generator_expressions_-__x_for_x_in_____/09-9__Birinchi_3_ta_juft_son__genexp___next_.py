try:
    n = int(input())
    if  n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    gen = (x for x in nums if x % 2 == 0)
    print(" ".join(str(next(gen, "END")) for _ in range(3)))