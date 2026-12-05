class FibonacciIter:
    def __init__(self, n):
        self.n = n 
        self.i = 0
        self.a = 0
        self.b = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        v = self.a 
        self.a, self.b = self.b, self.a + self.b 
        self.i += 1 
        return v 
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
        print(" ".join(str(x) for x in FibonacciIter(n)))