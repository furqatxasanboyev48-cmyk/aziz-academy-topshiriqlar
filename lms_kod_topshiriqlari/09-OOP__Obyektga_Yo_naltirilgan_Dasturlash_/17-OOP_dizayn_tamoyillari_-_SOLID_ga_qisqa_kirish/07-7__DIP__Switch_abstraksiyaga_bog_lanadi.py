from abc import ABC, abstractmethod
class Switchable(ABC):
    @abstractmethod
    def turn_on(self):
        pass
class Lamp(Switchable):
    def turn_on(self):
        return "Chiroq yondi"
class Fan(Switchable):
    def turn_on(self):
        return "Fan ishladi"
class Switch:
    def __init__(self, device):
        self.device = device
    def press(self):
        return self.device.turn_on()
t = input().strip()
dev = Lamp() if t == "lamp" else Fan()
print(Switch(dev).press())