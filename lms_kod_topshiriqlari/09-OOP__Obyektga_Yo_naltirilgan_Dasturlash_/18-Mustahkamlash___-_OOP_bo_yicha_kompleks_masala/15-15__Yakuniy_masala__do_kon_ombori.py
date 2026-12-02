class Mahsulot:
    def __init__(self, nom, soni):
        self.self = self
        self.nom = nom
        self.soni = soni
    def __str__(self):
        return f"{self.nom}: {self.soni}"
class Ombor:
    def __init__(self):
        self.mahsulotlar = {}
    def kirim(self, nom, soni):
        if nom in self.mahsulotlar:
            self.mahsulotlar[nom].soni += soni
        else:
            self.mahsulotlar[nom] = Mahsulot(nom, soni)
    def sotuv(self, nom, soni):
        if nom in self.mahsulotlar and self.mahsulotlar[nom].soni >= soni:
            self.mahsulotlar[nom].soni -= soni
            return True
        return False
n = int(input())
ombor = Ombor()
for _ in range(n):
    q = input().split()
    amal, nom, soni = q[0], q[1], int(q[2])
    if amal == "kirim":
        ombor.kirim(nom, soni)
    else:
        if not ombor.sotuv(nom, soni):
            print(f"Yetarli emas: {nom}")
for nom in sorted(ombor.mahsulotlar):
    print(ombor.mahsulotlar[nom])
            
        
        