from abc import ABC, abstractmethod
class Workable(ABC):
    @abstractmethod
    def work(self):
        pass
class Human(Workable):
    def work(self):
        return "Inson ishlayapti"
class Robot(Workable):
    def work(self):
        return "Robot ishlayapti"
t = input().strip()
w = Robot() if t == "robot" else Human()
print(w.work())