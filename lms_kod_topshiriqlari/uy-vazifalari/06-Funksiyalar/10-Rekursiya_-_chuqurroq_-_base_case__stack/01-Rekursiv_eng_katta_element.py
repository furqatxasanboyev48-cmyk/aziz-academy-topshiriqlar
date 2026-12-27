def eng_katta(sonlar):
    if len(sonlar) == 1:
        return sonlar[0]
    qolgan = eng_katta(sonlar[1:])
    if sonlar[0] > qolgan:
        return sonlar[0]
    return qolgan
sonlar = [int(x) for x in input().split()]
print(eng_katta(sonlar))