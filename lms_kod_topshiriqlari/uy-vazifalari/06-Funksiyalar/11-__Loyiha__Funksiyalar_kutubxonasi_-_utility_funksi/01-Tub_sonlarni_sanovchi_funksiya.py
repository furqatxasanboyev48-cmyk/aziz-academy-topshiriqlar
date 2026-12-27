def tubmi(n):
    if n < 2:
        return False
    d = 2
    while d < n:
        if n % d == 0:
            return False
        d = d + 1
    return True
a, b = [int(x) for x in input().split()]
soni = 0
for x in range(a, b + 1):
    if tubmi(x):
        soni = soni + 1
print(soni)