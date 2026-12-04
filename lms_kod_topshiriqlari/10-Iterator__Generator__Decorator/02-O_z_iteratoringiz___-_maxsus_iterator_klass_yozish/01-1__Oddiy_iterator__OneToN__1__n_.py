class OneToN:
    def __init__(self, n):
        self.n = n 
        self.cur = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.cur >= self.n:
            raise StopIteration
        self.cur += 1 
        return self.cur
try:
    n = int(input())
    if n < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in OneToN(n)]
    print(" ".join(vals) if vals else "NONE")