hisob = {"n": 0}
def sanagich(func):
    def wrapper(x):
        hisob["n"] += 1 
        return func(x)
    return wrapper
@sanagich
def fib(x):
    if x < 2:
        return x 
    return fib(x - 1) + fib(x - 2)
n = int(input())
fib(n)
print(hisob["n"])