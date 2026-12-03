class EvenRange:
    def __init__(self, a, b):
        self.cur = a if a % 2 == 0 else a + 1
        self.b = b 
    def __iter__(self):
        return self
    def __next__(self):
        if self.cur > self.b:
            raise StopIteration
        v = self.cur
        self.cur += 2 
        return v 
try:
    a = int(input())
    b = int(input())
    if a > b:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in EvenRange(a, b)]
    print(" ".join(vals) if vals else "NONE")
    