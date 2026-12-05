def count_up(n):
    for i in range(1, n + 1):
        yield i
try:
    n = int(input())
    if n < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in count_up(n)]
    print(" ".join(vals) if vals else "NONE")    