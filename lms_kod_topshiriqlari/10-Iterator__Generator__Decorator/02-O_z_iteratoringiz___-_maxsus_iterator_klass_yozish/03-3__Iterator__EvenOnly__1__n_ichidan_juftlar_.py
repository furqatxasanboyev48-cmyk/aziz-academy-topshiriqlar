class EvenOnly:
    def __init__(self, n):
        self.cur = 2 
        self.n = n 
    def __iter__(self):
        return self
    def __next__(self):
        if self.cur > self.n:
            raise StopIteration
        v = self.cur
        self.cur += 2
        return v 
try:
    n = int(input())
    if n < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in EvenOnly(n)]
    print(" ".join(vals) if vals else "NONE")
    