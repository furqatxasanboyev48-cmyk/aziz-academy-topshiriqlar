from dataclasses import dataclass 
@dataclass
class Point:
    x: int 
    y: int
a, b, newx = map(int, input().split())   
p = Point(a, b)
p.x = newx
print(p.x, p.y)