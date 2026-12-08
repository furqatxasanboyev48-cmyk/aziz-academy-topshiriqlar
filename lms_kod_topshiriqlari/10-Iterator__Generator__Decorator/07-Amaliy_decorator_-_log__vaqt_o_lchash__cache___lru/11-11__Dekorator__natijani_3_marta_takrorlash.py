def uch_marta(func):
    def wrapper(x):
        r = func(x)
        return ' '.join([str(r)] * 3)
    return wrapper
@uch_marta
def f(x):
    return x 
print(f(int(input())))