branchlar = input().split()
print(max(set(branchlar), key=branchlar.count))