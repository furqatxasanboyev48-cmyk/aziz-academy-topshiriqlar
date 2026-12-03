class RangeStep:
    def __init__(self, start, stop, step):
        self.cur = start 
        self.stop = stop 
        self.step = step
    def __iter__(self):
        return self 
    def __next__(self):
        if self.cur > self.stop:
            raise StopIteration
        v = self.cur
        self.cur += self.step
        return v 
try:
    start = int(input())
    stop = int(input())
    step = int(input())
    if step <= 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if start > stop:
        print("NONE")
    else:
        print(" ".join(str(x) for x in RangeStep(start, stop, step)))
        