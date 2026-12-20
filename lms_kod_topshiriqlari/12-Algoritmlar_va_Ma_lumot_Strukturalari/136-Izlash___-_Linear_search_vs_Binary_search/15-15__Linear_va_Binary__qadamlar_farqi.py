n = int(input())
m = n 
q = 0
while m > 0:
    m //= 2
    q += 1
print(n, q)