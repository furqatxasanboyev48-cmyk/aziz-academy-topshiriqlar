from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass
class Cash(Payment):
    def pay(self, amount):
        return f"Naqd: {amount}"
print(Cash().pay(int(input())))
    