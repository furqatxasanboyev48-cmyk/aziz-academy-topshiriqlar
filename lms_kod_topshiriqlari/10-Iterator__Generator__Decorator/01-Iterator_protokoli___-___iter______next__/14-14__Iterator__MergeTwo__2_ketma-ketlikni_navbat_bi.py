class MergeTwo:
    def __init__(self, a, b):
        self.a = a 
        self.b = b 
        self.i = 0
        self.j = 0 
        self.turn = 0
    def __iter__(self):
        return self
    def __next__(self):
        while self.i < len(self.a) or self.j < len(self.b):
            if self.turn == 0:
                self.turn = 1
                if self.i < len(self.a):
                    v = self.a[self.i]
                    self.i += 1
                    return v 
            else:
                self.turn = 0
                if self.j < len(self.b):
                    v = self.b[self.j]
                    self.j += 1 
                    return v 
        raise StopIteration
try:
    n = int(input())
    if n < 0:
        raise ValueError
    a = []
    for _ in range(n):
        s = input().strip()
        if not s:
            raise ValueError
        a.append(s)
    m = int(input())
    if m < 0:
        raise ValueError
    b = []
    for _ in range(m):
        s = input().strip()
        if not s:
            raise ValueError
        b.append(s)
except ValueError:
    print("BAD")
else:
    vals = list(MergeTwo(a, b))
    print(" ".join(vals) if vals else "NONE")
    
                    