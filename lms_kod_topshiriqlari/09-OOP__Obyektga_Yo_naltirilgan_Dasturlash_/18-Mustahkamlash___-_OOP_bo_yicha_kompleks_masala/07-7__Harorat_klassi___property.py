class Harorat:
    def __init__(self, selsiy):
        self.selsiy = selsiy
    @property
    def kelvin(self):
        return self.selsiy + 273
    @property
    def holat(self):
        if self.selsiy < 10:
            return "Sovuq"
        elif self.selsiy < 25:
            return "Iliq"
        return "Issiq"
h = Harorat(int(input()))  
print(f"Kelvin: {h.kelvin}")
print(f"Holat: {h.holat}")
        