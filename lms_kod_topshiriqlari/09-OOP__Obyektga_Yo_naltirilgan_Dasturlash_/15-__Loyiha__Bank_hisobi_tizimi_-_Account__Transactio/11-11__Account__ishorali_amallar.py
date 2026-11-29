class Account:
    def __init__(self, balance):
        self.balance = balance
    def apply(self, op):
        self.balance += op 
b = int(input())
ops = list(map(int, input().split()))
a = Account(b)
for op in ops:
    a.apply(op)
print(a.balance)