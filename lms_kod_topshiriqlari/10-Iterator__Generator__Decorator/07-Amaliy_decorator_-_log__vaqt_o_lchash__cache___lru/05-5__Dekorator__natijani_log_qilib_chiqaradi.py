def log_result(func):
    def wrapper(x):
        r = func(x)
        print("natija =", r)
        return r 
    return wrapper
@log_result
def kvadrat(x):
    return x * x 
kvadrat(int(input()))