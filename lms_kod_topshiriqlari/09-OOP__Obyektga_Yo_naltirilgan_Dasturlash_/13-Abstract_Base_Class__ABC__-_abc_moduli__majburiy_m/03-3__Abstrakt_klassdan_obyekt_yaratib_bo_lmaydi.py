from abc import ABC, abstractmethod
class Worker(ABC):
    @abstractmethod
    def work(self):
        pass
class Dev(Worker):
    def work(self):
        return "ishlayapti"
choice = input().strip()
if choice == "dev":
    print(Dev().work())
else:
    try:
        Worker()
        print("?")
    except TypeError:
        print("Worker abstrakt")