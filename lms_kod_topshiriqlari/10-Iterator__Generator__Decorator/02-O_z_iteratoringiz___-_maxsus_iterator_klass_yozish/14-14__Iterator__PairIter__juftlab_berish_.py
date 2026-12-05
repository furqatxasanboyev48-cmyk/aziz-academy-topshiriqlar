class PairIter:
    def __init__(self, items):
        self.items = items
        self.i = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.i + 1 >= len(self.items):
            raise StopIteration
        pair = (self.items[self.i], self.items[self.i + 1])
        self.i += 2
        return pair 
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
except ValueError:
    print("BAD")
else:
    vals = ["({},{})".format(a, b) for a, b in PairIter(items)]
    print(" ".join(vals) if vals else "NONE")
                          