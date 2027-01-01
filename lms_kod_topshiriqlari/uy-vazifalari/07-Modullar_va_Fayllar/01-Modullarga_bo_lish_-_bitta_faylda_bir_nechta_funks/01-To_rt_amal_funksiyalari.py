def qosh(a, b):
    return a + b 
def ayir(a, b):
    return a - b 
def kopaytir(a, b):
    return a * b 
def bol(a, b):
    return a // b 
a, b = [int(x) for x in input().split()]
print(qosh(a, b))
print(ayir(a, b))
print(kopaytir(a, b))
print(bol(a, b))