def check(x):
    if x < 0:
        raise ValueError("manfiy son")
    return x * x
nums = list(map(int, input().split()))
for x in nums:
    try:
        print(check(x))
    except ValueError as e:
        print(e)