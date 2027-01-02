nums = [int(x) for x in input().split()]
def digit_sum(x):
    s = 0
    for d in str(x):
        s += int(d)
    return s
nums.sort(key=lambda x: (digit_sum(x), x))
print(' '.join(str(x) for x in nums))