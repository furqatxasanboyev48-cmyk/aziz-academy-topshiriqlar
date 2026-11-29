from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Square(Shape):
    def __init__(self, s):
        self.s = s 
    def area(self):
        return self.s * self.s 
class Circle(Shape):
    def __init__(self, r):
        self.r = r 
    def area(self):
        return round(3.14 * self.r * self.r, 2)
parts = input().split()
if parts[0] == "kv":
    sh = Square(int(parts[1]))
else:
    sh = Circle(int(parts[1]))
print(sh.area())