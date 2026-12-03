class TakeWhilePositive:
    def __init__(self, nums):
        self.nums = nums
        self.i = 0
    def __iter__(self):
        return self 
    def __next__(self):
        if self.i < len(self.nums) and self.nums[self.i] > 0:
            v = self.nums[self.i]
            self.i += 1 
            return v 
        raise StopIteration
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    vals = [str(x) for x in TakeWhilePositive(nums)]
    print(" ".join(vals) if vals else "NONE")