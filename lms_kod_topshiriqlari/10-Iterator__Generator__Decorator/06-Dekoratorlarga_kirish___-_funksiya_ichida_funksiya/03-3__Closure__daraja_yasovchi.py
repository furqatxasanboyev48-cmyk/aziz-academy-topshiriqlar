def make_power(p):
    def f(x):
        return x ** p 
    return f 
p, x = map(int, input().split())
print(make_power(p)(x))