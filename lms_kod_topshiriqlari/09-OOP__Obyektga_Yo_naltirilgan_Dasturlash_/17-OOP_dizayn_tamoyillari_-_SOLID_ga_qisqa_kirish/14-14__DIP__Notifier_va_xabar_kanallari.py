from abc import ABC, abstractmethod
class Channel(ABC):
    @abstractmethod
    def send(self, msg):
        pass
class Email(Channel):
    def send(self, msg):
        return f"Email: {msg}"
class SMS(Channel):
    def send(self, msg):
        return f"SMS: {msg}"
class Notifier:
    def __init__(self, channel):
        self.channel = channel
    def notify(self, msg):
        return self.channel.send(msg)
parts = input().split()
ch = Email() if parts[0] == "email" else SMS()
print(Notifier(ch).notify(parts[1]))
        