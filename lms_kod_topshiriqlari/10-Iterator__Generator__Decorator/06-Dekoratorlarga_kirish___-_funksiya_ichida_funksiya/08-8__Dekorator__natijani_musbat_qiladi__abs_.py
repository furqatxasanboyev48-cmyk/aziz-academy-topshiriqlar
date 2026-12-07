def musbat(func):
    def wrapper(x):
        r = func(x)
        return r if r >= 0 else -r 
    return wrapper
@musbat
def f(x):
    return x 
print(f(int(input())))