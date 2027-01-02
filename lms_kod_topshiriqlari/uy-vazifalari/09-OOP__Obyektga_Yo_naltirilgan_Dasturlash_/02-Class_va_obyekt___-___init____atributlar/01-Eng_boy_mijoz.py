class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
n = int(input())
hisoblar = []
for _ in range(n):
    q = input().split()
    hisoblar.append(Account(q[0], int(q[1])))
eng = hisoblar[0]
for h in hisoblar:
    if h.balance > eng.balance:
        eng = h
print(eng.owner)