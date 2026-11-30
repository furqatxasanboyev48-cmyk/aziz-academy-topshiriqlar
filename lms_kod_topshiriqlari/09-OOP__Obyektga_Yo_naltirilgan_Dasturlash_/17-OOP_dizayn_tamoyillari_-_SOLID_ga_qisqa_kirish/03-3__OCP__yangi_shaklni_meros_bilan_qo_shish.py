class Shape:
    def area(self):
        return 0 
class Square(Shape):
    def __init__(self, s):
        self.s = s 
    def area(self):
        return self.s * self.s 
class Triangle(Shape):
    def __init__(self, b, h):
        self.b = b 
        self.h = h 
    def area(self):
        return self.b * self.h // 2 
parts = input().split()
if parts[0] == "kv":
    sh = Square(int(parts[1]))
else:
    sh = Triangle(int(parts[1]), int(parts[2]))
print(sh.area())    