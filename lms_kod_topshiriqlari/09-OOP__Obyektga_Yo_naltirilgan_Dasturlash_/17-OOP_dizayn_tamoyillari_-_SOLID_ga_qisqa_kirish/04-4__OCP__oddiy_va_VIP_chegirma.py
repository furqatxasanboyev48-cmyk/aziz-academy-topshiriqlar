class Discount:
    def apply(self, price):
        return price
class VipDiscount(Discount):
    def apply(self, price):
        return price * 80 // 100
parts = input().split()
d = VipDiscount() if parts[0] == "vip" else Discount()
print(d.apply(int(parts[1])))
    