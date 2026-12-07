def kopaytiruvchi(n):
    def ichki(x):
        return n * x 
    return ichki
n, x = map(int, input().split())
f = kopaytiruvchi(n)
print(f(x))