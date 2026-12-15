m = input().split()
print(max(set(m), key=m.count))