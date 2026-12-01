class BankAccount:
    def __init__(self, balance):
        self._balance = balance
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
    def get_balance(self):
        return self._balance
try:
    balance = int(input().strip())
    q = int(input().strip())
    if balance < 0 or q < 0:
        raise ValueError
    acc = BankAccount(balance)
    for _ in range(q):
        parts = input().split()
        if len(parts) != 2:
            raise ValueError
        op, amount = parts[0], int(parts[1])
        if op == "DEP":
            acc.deposit(amount)
        elif op == "WDR":
            acc.withdraw(amount)
        else:
            raise ValueError
    print(acc.get_balance())
except ValueError:
    print("BAD")
            