def log_call(func):
    def wrapper(x):
        print(f"f({x}) = {func(x)}")
        return func(x)
    return wrapper
@log_call
def kub(x):
    return x ** 3
kub(int(input()))
