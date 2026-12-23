a = list(map(int, input().split()))
toq = [x for x in a if x % 2 == 1]
juft = [x for x in a if x % 2 == 0]
print(*(toq + juft))