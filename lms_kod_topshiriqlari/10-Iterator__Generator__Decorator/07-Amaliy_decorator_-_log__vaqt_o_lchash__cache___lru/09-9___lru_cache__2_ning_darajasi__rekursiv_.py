from functools import lru_cache
@lru_cache(maxsize=None)
def p(n):
    if n == 0:
        return 1 
    return 2 * p(n - 1)
print(p(int(input())))