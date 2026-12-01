class ShippingBase:
    def price(self, weight):
        return 1000 + 200 * weight
class ShippingExpress(ShippingBase):
    def price(self, weight):
        return super().price(weight) + 500
kind = input().strip()
try:
    weight = int(input().strip())
except ValueError:
    print("BAD")
else:
    classes = {"BASE": ShippingBase, "EXPRESS": ShippingExpress}
    if kind in classes and weight >= 0:
        print(classes[kind]().price(weight))
    else:
        print("BAD")
