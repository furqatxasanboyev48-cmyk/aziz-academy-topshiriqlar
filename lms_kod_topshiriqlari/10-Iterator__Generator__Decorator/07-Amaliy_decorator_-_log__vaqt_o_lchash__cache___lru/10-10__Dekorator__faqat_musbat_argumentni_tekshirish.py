def faqat_musbat(func):
    def wrapper(x):
        if x < 0:
            return "Xato"
        return func(x)
    return wrapper
@faqat_musbat
def ildiz(x):
    return int(x ** 0.5)
print(ildiz(int(input())))