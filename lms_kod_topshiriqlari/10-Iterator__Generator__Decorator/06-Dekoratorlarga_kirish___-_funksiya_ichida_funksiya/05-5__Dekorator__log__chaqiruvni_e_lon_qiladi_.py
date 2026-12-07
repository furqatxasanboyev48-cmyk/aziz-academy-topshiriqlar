def log(func):
    def wrapper(x):
        print("LOG: chaqirildi")
        return func(x)
    return wrapper
@log
def kvadrat(x):
    return x * x 
print(kvadrat(int(input())))