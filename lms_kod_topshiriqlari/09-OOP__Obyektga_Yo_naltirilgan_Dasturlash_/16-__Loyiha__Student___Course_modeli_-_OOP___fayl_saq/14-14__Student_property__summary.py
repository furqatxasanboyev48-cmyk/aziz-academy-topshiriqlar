class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age 
        self.grade = grade
    @property
    def summary(self):
        return f"{self.name}, {self.age}, baho: {self.grade}"
parts = input().split()
print(Student(parts[0], int(parts[1]), int(parts[2])).summary)