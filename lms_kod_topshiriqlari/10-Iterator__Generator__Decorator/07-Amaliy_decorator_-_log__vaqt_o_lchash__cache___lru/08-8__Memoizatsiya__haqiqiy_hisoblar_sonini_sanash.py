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
def kvadrat(n):
    return n * n 
nums = list(map(int, input().split()))
for x in nums:
    kvadrat(x)
print(hisob["calc"])