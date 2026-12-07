def make_adder(a):
    def add(b):
        return a + b 
    return add
a, b = map(int, input().split())
print(make_adder(a)(b))