class MyRange:
    def __init__(self, n):
        self.n = n 
    def __iter__(self):
        return iter(range(1, self.n + 1))
try:
    n = int(input())
    if n < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    r = MyRange(n)
    s1 = sum(r)
    s2 = sum(r)
    print("S1={} S2={}".format(s1, s2))