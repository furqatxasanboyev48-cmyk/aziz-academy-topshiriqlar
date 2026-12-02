class Shakl:
    def yuza(self):
        return 0 
class Kvadrat(Shakl):
    def __init__(self, a):
        self.a = a 
    def yuza(self):
        return self.a * self.a 
class Tortburchak(Shakl):
    def __init__(self, a, b):
        self.a = a 
        self.b = b 
    def yuza(self):
        return self.a * self.b 
n = int(input())
shakllar = []
for _ in range(n):
    q = input().split()
    if q[0] == "kvadrat":
        shakllar.append(Kvadrat(int(q[1])))
    else:
        shakllar.append(Tortburchak(int(q[1]), int(q[2])))
jami = 0
for sh in shakllar:
    print(sh.yuza())
    jami += sh.yuza()
print(f"Jami: {jami}")