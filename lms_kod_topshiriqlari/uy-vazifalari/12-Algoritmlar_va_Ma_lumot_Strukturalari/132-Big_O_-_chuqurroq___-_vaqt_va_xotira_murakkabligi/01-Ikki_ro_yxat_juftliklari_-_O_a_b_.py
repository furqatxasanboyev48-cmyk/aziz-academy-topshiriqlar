a,b = input().split()
a = int(a)
b = int(b)
count = 0
for i in range(a):
    for j in range(b):
        count += 1
print(count)