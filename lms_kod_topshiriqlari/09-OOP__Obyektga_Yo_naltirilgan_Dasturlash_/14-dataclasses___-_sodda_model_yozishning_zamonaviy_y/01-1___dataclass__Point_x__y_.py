from dataclasses import dataclass 
@dataclass
class Point:
    x: int 
    y: int 
a, b = map(int, input().split())
p = Point(a, b)
print(p.x, p.y)