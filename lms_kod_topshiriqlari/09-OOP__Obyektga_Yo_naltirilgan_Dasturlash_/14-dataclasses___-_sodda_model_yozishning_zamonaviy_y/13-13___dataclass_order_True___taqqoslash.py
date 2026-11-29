from dataclasses import dataclass
@dataclass(order=True)
class Version:
    major: int 
a = int(input())
b = int(input())
print(Version(a) < Version(b))