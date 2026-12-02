class Talaba:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh
    @classmethod
    def matndan(cls, matn):
        ism, yosh = matn.split(",")
        return cls(ism, int(yosh))
    @staticmethod
    def kattami(yosh):
        return yosh >= 18
t = Talaba.matndan(input())
print(f"{t.ism}, {t.yosh} yosh")
if Talaba.kattami(t.yosh):
    print("Voyaga yetgan")
else:
    print("Voyaga yetmagan")
        
        