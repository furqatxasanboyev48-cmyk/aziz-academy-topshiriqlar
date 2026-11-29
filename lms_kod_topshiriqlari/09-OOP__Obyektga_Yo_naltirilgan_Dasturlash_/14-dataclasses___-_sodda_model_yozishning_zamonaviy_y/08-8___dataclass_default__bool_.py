from dataclasses import dataclass
@dataclass
class Config:
    name: str 
    debug: bool = False
print(Config(input()).debug)