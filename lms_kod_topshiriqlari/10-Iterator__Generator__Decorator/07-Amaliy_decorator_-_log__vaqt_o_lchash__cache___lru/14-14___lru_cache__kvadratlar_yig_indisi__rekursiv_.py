from functools import lru_cache
@lru_cache(maxsize=None)
def ssq(n):
    if n == 0:
        return 0 
    return n * n + ssq(n - 1)
print(ssq(int(input())))