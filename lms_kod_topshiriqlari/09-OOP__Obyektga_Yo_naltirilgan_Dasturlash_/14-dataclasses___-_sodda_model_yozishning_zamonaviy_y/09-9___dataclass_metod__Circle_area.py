from dataclasses import dataclass 
@dataclass 
class Circle:
    r: int 
    def area(self):
        return round(3.14 * self.r * self.r, 2)
print(Circle(int(input())).area())