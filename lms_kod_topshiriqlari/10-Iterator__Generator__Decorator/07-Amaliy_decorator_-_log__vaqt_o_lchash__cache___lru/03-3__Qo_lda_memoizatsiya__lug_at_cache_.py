def memo(func):
    cache = {}
    def wrapper(n):
        if n not in cache:
            cache[n] = func(n)
        return cache[n]
    return wrapper
@memo
def kvadrat(n):
    return n * n 
print(kvadrat(int(input())))