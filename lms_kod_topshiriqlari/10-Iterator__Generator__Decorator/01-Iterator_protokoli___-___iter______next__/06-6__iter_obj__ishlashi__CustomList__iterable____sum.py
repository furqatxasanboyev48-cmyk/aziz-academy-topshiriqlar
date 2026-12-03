class CustomList:
    def __init__(self, nums):
        self.nums = nums
    def __iter__(self):
        return iter(self.nums)
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    total = 0
    for x in CustomList(nums):
        total += x
    print(total)