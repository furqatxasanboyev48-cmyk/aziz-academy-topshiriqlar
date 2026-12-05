def evens(nums):
    for x in nums:
        if x % 2 == 0:
            yield x 
def squares(nums):
    for x in nums:
        yield x * x 
try:
    n = int(input())
    if n < 0:
        raise ValueError
    nums = [int(input()) for _ in range(n)]
except ValueError:
    print("BAD")
else:
    print(sum(squares(evens(nums))))