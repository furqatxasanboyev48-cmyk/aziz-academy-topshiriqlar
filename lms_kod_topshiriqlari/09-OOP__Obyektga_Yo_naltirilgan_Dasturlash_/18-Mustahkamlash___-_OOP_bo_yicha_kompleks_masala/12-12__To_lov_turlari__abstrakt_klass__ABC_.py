from abc import ABC, abstractmethod
class Tolov(ABC):
    @abstractmethod
    def jami(self, summa):
        pass
class Naqd(Tolov):
    def jami(self, summa):
        return summa
class Karta(Tolov):
    def jami(self, summa):
        return summa + summa // 100
class Muddatli(Tolov):
    def jami(self, summa):
        return summa + summa // 10
tur = input()
summa = int(input())
if tur == "naqd":
    t = Naqd()
elif tur == "karta":
    t = Karta()
else:
    t = Muddatli()
print(f"To'lov: {t.jami (summa)}")
        