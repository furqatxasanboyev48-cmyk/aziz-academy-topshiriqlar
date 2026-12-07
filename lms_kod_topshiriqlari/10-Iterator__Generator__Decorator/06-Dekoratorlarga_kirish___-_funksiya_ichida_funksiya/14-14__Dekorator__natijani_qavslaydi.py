def qavsla(func):
    def wrapper(x):
        return "[" + str(func(x)) + "]"
    return wrapper
@qavsla
def f(x):
    return x * x 
print(f(int(input())))