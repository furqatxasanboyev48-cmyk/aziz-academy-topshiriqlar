class Mashina:
    def __init__(self, nom, tezlik=0):
        self.nom = nom
        self.tezlik = tezlik
    def tezlat(self, q):
        self.tezlik += q 
    def sekinlat(self, q):
        self.tezlik -= q 
        if self.tezlik < 0:
            self.tezlik = 0 
    def __str__(self):
        return f"{self.nom}: {self.tezlik} km/soat"
nom = input()
n = int(input())
m = Mashina(nom)
for _ in range(n):
    amal, son = input().split()
    if amal == "tezlat":
        m.tezlat(int(son))
    else:
        m.sekinlat(int(son))
print(m)

    