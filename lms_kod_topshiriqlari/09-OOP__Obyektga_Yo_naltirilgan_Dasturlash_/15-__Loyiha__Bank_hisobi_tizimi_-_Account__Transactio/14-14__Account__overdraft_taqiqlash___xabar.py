class Account:
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, x):
        if x > self.balance:
            return "Xato: mablag' yetarli emas"
        self.balance -= x 
        return f"Yangi balans: {self.balance}"
b, w = map(int, input().split())
print(Account(b).withdraw(w))