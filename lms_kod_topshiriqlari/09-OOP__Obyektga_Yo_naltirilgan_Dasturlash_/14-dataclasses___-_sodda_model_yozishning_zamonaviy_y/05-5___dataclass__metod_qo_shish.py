from dataclasses import dataclass 
@dataclass 
class Rectangle:
    w: int 
    h: int 
    def area(self):
        return self.w * self.h 
a, b = map(int, input().split())
print(Rectangle(a, b).area())