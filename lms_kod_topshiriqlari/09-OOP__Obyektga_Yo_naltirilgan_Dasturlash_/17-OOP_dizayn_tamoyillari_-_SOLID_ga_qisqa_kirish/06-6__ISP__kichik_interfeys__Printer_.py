from abc import ABC, abstractmethod
class Printer(ABC):
    @abstractmethod
    def print_doc(self, name):
        pass
class SimplePrinter(Printer):
    def print_doc(self, name):
        return f"{name} chop etildi"
print(SimplePrinter().print_doc(input()))    
    