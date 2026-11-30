class Payment:
    def pay(self, amount):
        return f"To'landi: {amount}"
class CardPayment(Payment):
    def pay(self, amount):
        return f"Karta orqali: {amount}"
parts = input().split()
p = CardPayment() if parts[0] == "card" else Payment()
print(p.pay(int(parts[1])))