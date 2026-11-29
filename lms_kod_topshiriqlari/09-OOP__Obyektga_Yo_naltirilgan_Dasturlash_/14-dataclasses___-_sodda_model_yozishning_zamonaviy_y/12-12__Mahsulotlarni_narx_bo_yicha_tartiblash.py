from dataclasses import dataclass
@dataclass
class Item:
    name: str 
    price: int 
items = [Item("x", p) for p in map(int, input().split())]
items.sort(key=lambda i: i.price)
print(' '.join(str(i.price) for i in items))