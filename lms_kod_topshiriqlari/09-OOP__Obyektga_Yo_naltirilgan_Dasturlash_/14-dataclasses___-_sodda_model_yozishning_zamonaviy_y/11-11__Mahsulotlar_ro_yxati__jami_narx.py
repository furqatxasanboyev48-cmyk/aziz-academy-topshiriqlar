from dataclasses import dataclass
@dataclass
class Item:
    price: int 
prices = list(map(int, input().split()))    
items = [Item(p) for p in prices]
print(sum(i.price for i in items))