tub_soni = 0
while True:
    n = int(input().strip())
    if n == 0:
        break
    if n < 2:
        continue
    d = 2
    tub = True
    while d * d <= n:
        if n % d == 0:
            tub = False
            break
        d += 1
    if tub:
        tub_soni += 1
print(tub_soni)