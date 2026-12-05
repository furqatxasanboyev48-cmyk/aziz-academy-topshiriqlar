def evens(a, b):
    for x in range(a, b + 1):
        if x % 2 == 0:
            yield x 
try:
    a = int(input())
    b = int(input())
    if a > b:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in evens(a, b)]
    print(" ".join(vals) if vals else "NONE")