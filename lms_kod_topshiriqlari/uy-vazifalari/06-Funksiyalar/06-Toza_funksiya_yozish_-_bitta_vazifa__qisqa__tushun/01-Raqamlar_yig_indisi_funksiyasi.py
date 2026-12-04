def raqamli_yigindisi(n):
    yigindi = 0
    while n > 0:
        yigindi = yigindi + n % 10
        n = n // 10
    return yigindi
son = int(input())
print(raqamli_yigindisi(son))