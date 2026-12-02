class Countdown:
    def __init__(self, n):
        self.cur = n 
    def __iter__(self):
        return self
    def __next__(self):
        if self.cur < 1:
            raise StopIteration
        v = self.cur
        self.cur -= 1 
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
        print(" ".join(str(x) for x in Countdown(n)))
        
            