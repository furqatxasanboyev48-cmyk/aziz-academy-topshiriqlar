from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def wheels(self):
        pass
class Car(Vehicle):
    def wheels(self):
        return 4 
class Bike(Vehicle):
    def wheels(self):
        return 2 
t = input().strip()
v = Car() if t == "car" else Bike()
print(v.wheels())
        