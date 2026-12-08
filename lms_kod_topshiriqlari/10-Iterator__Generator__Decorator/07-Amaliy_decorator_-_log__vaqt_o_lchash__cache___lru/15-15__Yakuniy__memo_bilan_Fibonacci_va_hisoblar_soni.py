hisob = {"calc": 0}
def memo(func):
    cache = {}
    def wrapper(n):
        if n not in cache:
            hisob["calc"] += 1
            cache[n] = func(n)
        return cache[n]
    return wrapper
@memo
def fib(n):
    if n < 2:
        return n 
    return fib(n - 1) + fib(n - 2)
n = int(input())
print(fib(n))
print(hisob["calc"])