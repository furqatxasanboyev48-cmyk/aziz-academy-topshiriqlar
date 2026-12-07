def plus_one(func):
    def wrapper(x):
        return func(x) + 1
    return wrapper
@plus_one
def f(x):
    return x 
print(f(int(input())))