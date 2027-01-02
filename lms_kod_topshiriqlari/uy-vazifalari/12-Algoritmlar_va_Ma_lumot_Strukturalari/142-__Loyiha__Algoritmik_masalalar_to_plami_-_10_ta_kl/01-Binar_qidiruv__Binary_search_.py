n = int(input())
nums = list(map(int, input().split()))
target = int(input())
lo, hi = 0, n - 1
ans = -1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] == target:
        ans = mid
        break
    elif nums[mid] < target:
        lo = mid + 1
    else:
        hi  =mid - 1
print(ans)