class TakeFirstK:
    def __init__(self, items, k):
        self.items = items
        self.k = k 
        self.i = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.i >= self.k or self.i >= len(self.items):
            raise StopIteration
        v = self.items[self.i]
        self.i += 1 
        return v 
try:
    n = int(input())
    if n < 0:
        raise ValueError
    items = []
    for _ in range(n):
        s = input().strip()
        if not s:
            raise ValueError
        items.append(s)
    k = int(input())
    if k < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    vals = list(TakeFirstK(items, k))
    print(" ".join(vals) if vals else "NONE")