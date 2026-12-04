class Squares:
    def __init__(self, n):
        self.n = n 
        self.i = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        self.i += 1
        return self.i * self.i 
try:
    n = int(input())
    if n < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if n == 0:
        print("NONE")
    else:
        print(" ".join(str(x) for x in Squares(n)))
            