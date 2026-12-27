def min_max(sonlar):
    return (min(sonlar), max(sonlar))
sonlar = [int(x) for x in input().split()]
a, b = min_max(sonlar)
print(a, b)