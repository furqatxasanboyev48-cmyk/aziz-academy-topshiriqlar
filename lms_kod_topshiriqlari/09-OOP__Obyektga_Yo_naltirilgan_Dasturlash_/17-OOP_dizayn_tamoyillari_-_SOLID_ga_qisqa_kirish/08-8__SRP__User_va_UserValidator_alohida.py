class User:
    def __init__(self, name):
        self.name = name
class UserValidator:
    def valid(self, user):
        return "Ha" if len(user.name) >= 3 else "Yo'q"
print(UserValidator().valid(User(input())))    
