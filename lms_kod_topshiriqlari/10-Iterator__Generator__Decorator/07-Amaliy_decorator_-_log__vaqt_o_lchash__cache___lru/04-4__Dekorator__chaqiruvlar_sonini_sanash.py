def sanagich(func):
    def wrapper(x):
        wrapper.calls += 1 
        return func(x)
    wrapper.calls = 0
    return wrapper
@sanagich
def f(x):
    return x 
n = int(input())
for i in range(n):
    f(i)
print(f.calls)