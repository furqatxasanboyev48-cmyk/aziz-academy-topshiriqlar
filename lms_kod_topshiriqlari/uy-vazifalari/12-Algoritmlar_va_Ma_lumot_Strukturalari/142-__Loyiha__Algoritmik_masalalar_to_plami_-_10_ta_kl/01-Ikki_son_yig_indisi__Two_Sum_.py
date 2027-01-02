n = int(input())
nums = list(map(int, input().split()))
target = int(input())
found = False
for i in range(n):
    for j in range(i + 1, n):
        if nums[i] + nums[j] == target:
            print(i,j)
            found = True
            break
    if found:
        break
if not found:
    print(-1)