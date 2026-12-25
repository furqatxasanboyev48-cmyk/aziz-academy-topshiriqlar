def malumot(**kwargs):
    natija = []
    for kalit in kwargs:
        natija.append(f"{kalit}: {kwargs[kalit]}")
    return natija 
n = int(input())
juftlar = {}
for _ in range(n):
    qator = input()
    kalit, qiymat = qator.split("=")
    juftlar[kalit] = qiymat
for satr in malumot(**juftlar):
    print(satr)