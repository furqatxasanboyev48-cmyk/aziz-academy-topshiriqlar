def katta(func):
    def wrapper(s):
        return func(s).upper()
    return wrapper
@katta
def ber(s):
    return s 
print(ber(input()))