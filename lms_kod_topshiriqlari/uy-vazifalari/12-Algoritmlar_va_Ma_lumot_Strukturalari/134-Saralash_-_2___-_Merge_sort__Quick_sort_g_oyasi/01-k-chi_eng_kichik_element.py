arr = [int(x) for x in input().split()]
k = int(input())
arr.sort()
print(arr[k - 1])