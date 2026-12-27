def ortacha(sonlar):
    return round(sum(sonlar) / len(sonlar), 2)
sonlar = [int(x) for x in input().split()]
print(ortacha(sonlar))