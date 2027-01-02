n = int(input())
nums = list(map(int, input().split()))
try:
    assert n > 0, "bosh royxat"
    assert len(nums) == n, "son mos emas"
    print(sum(nums) // n)
except AssertionError as e:
    print(e)