def eng_kata(sonlar):
    return max(sonlar)
def eng_kichik(sonlar):
    return min(sonlar)
def diapazon(sonlar):
    return eng_kata(sonlar) - eng_kichik(sonlar)
sonlar = [int(x) for x in input().split()]
print(eng_kata(sonlar))
print(eng_kichik(sonlar))
print(diapazon(sonlar))