class WindowIter:
    def __init__(self, nums, k):
        self.nums = nums
        self.k = k 
        self.i = 0 
    def __iter__(self):
        return self
    def __next__(self):
        if self.i + self.k > len(self.nums):
            raise StopIteration
        w = tuple(self.nums[self.i:self.i + self.k])
        self.i += 1
        return w 
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
    k = int(input())
    if k <= 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    if k > n:
        print("NONE")
    else:
        print(" ".join(str(sum(w)) for w in WindowIter(nums, k)))
        
    