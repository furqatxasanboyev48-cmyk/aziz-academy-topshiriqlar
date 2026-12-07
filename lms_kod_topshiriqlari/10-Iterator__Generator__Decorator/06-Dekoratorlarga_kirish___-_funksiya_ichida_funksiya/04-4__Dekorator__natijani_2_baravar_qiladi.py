def ikki_barobar(func):
    def wrapper(x):
        return func(x) * 2
    return wrapper
@ikki_barobar
def son(x):
    return x 
print(son(int(input())))