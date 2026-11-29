class Account:
    def __init__(self):
        self.balance = 0 
    def deposit(self, x):
        self.balance += x 
    def withdraw(self, x):
        if x <= self.balance:
            self.balance -= x 
import sys
data = sys.stdin.read().split("\n")
n = int(data[0])
acc = Account()
for i in range(1, n + 1):
    cmd, amt = data[i].split()
    if cmd == "deposit":
        acc.deposit(int(amt))
    else:
        acc.withdraw(int(amt))
print(acc.balance)