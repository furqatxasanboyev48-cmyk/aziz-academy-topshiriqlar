class Letters:
    def __init__(self, n):
        self.n = min(n, 26)
        self.i = 0 
    def __iter__(self):
        return self
    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        ch = chr(ord("a") + self.i)
        self.i += 1 
        return ch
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
        print(" ".join(Letters(n)))
                      
       