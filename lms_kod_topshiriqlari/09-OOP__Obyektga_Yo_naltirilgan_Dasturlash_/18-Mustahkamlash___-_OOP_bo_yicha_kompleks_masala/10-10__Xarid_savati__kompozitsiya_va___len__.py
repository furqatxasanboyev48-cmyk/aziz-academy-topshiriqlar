class Mahsulot:
    def __init__(self, nom, narx, soni):
        self.nom = nom 
        self.narx = narx
        self.soni = soni
    def jami(self):
        return self.narx * self.soni
class Savat:
    def __init__(self):
        self.mahsulotlar = []
    def qosh(self, m):
        self.mahsulotlar.append(m)
    def __len__(self):
        return len(self.mahsulotlar)
    def jami(self):
        s = 0
        for m in self.mahsulotlar:
            s += m.jami()
        return s 
n = int(input())
savat = Savat()
for _ in range(n):
    q = input().split()
    savat.qosh(Mahsulot(q[0], int(q[1]), int(q[2])))
print(f"Mahsulotlar: {len(savat)}")
print(f"Jami: {savat.jami()}")
        