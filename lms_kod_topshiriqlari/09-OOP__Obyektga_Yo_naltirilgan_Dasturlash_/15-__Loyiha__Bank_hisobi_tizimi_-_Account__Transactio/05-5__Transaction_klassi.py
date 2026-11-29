class Transaction:
    def __init__(self, kind, amount):
        self.kind = kind 
        self.amount = amount 
    def show(self):
        return f"{self.kind}: {self.amount}"
parts = input().split()
print(Transaction(parts[0], int(parts[1])).show())