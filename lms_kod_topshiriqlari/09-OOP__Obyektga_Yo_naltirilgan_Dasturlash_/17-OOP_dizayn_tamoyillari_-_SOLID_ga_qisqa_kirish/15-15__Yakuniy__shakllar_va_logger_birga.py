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
class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w 
        self.h = h 
    def area(self):
        return self.w * self.h 
class Logger(ABC):
    @abstractmethod
    def log(self, value):
        pass
class ConsoleLogger(Logger):
    def log(self, value):
        return f"Yuza = {value}"
parts = input().split()
if parts[0] == "kv":
    sh = Square(int(parts[1]))
else:
    sh = Rectangle(int(parts[1]), int(parts[2]))
print(ConsoleLogger().log(sh.area()))    