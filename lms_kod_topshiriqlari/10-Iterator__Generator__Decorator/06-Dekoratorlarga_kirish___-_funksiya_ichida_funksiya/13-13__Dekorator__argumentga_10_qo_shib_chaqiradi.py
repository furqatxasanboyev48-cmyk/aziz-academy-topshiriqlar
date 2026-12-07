def plus10_arg(func):
    def wrapper(x):
        return func(x + 10)
    return wrapper
@plus10_arg
def f(x):
    return x 
print(f(int(input())))