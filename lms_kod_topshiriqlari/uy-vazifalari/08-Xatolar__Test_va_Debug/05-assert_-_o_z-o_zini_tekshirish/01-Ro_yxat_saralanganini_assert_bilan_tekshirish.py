nums = list(map(int, input().split()))
try:
    for i in range(len(nums) - 1):
        assert nums[i] <= nums[i+1], "saralanmagan"
    print("saralangan")
except AssertionError as e:
    print(e)