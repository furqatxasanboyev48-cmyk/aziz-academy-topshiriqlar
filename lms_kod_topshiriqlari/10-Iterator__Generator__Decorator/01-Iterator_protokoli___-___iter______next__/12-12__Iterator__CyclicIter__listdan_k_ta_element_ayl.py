class CyclicIter:
    def __init__(self, items, k):
        self.items = items
        self.k = k 
        self.i = 0 
    def __iter__(self):
        return self 
    def __next__(self):
        if self.i >= self.k:
            raise StopIteration
        v = self.items[self.i % len(self.items)]
        self.i += 1 
        return v 
try:
    n = int(input())
    if n < 0:
        raise ValueError
    items = [input() for _ in range(n)]
    k = int(input())
    if k < 0:
        raise ValueError
    if n == 0 and k > 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if k == 0:
        print("NONE")
    else:
        print(" ".join(CyclicIter(items, k)))
        