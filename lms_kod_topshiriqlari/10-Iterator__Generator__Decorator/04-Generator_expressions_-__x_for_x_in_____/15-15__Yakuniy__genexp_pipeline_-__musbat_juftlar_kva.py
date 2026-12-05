try: 
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    vals = [x * x for x in nums if x > 0 and x % 2 == 0]
    if not vals:
        print("NONE")
    else:
        print(int(sum(v for v in vals) / len(vals)))