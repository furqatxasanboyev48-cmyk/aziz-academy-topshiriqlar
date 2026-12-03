class UniqueIter:
    def __init__(self, nums):
        self.nums = nums
        self.i = 0 
        self.prev = object()
    def __iter__(self):
        return self
    def __next__(self):
        while self.i < len(self.nums):
            v = self.nums[self.i]
            self.i += 1 
            if v != self.prev:
                self.prev = v 
                return  v 
        raise StopIteration
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in UniqueIter(nums)]
    print(" ".join(vals) if vals else "NONE")