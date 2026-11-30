class Student:
    def __init__(self, name, age):
        self.name = name 
        self.age = age 
    def info(self):
        return f"{self.name}, {self.age} yosh"
parts = input().split()
print(Student(parts[0], int(parts[1])).info())