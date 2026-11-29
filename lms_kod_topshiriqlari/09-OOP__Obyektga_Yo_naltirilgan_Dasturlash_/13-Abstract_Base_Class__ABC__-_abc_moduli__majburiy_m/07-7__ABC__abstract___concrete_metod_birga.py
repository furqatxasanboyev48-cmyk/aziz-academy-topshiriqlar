from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    def describe(self):
        return f"Yuza: {self.area()}"
class Square(Shape):
    def __init__(self, s):
        self.s = s 
    def area(self):
        return self.s * self.s 
print(Square(int(input())).describe())
