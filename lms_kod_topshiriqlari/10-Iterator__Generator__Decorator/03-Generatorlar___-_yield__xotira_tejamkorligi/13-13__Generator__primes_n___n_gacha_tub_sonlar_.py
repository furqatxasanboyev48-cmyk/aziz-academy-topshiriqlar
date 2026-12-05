def primes(n):
    for x in range(2, n + 1):
        if all(x % d != 0 for d in range(2, int(x ** 0.5) + 1)):
            yield x 
try:
    n = int(input())
    if n < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in primes(n)]
    print(" ".join(vals) if vals else "NONE")