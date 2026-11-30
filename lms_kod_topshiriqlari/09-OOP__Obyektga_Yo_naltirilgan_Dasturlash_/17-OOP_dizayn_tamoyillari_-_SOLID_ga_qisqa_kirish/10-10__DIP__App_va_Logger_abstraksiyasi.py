from abc import ABC, abstractmethod
class Logger(ABC):
    @abstractmethod
    def log(self, msg):
        pass
class ConsoleLogger(Logger):
    def log(self, msg):
        return f"[LOG] {msg}"
class App:
    def __init__(self, logger):
        self.logger = logger
    def run(self, msg):
        return self.logger.log(msg)
print(App(ConsoleLogger()).run(input()))    