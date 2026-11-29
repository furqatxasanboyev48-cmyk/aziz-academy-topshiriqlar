class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def __str__(self):
        return f"{self.owner}: {self.balance} so'm"
parts = input().split()
print(Account(parts[0], int(parts[1])))