from dataclasses import dataclass
@dataclass
class Kitob:
    nom: str 
    muallif: str 
    sahifa: int 
    def qalinmi(self):
        return self.sahifa > 300
nom = input()
muallif = input()
sahifa = int(input())
k = Kitob(nom, muallif, sahifa)
print(k)
if k.qalinmi():
    print("Qalin")
else:
    print("Yupqa")