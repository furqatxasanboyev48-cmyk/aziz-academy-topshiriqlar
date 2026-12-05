def countdown(n):
    for i in range(n, 0, -1):
        yield i 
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
        print(" ".join(str(x) for x in countdown(n)))