def fib(n):
    a, b = 0, 1
    for _ in range(n):
        yield a 
        a, b = b, a + b 
try:
    n = int(input())
    if n < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if n == 0:
        print(0)
    else:
        print(" ".join(str(x) for x in fib(n)))