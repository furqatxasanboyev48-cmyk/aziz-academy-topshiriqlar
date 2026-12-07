def kvadratga(func):
    def wrapper(x):
        r = func(x)
        return r * r 
    return wrapper
@kvadratga
def f(x):
    return x 
print(f(int(input())))