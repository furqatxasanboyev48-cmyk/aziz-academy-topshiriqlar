class Student:
    def __init__(self, name):
        self.name = name 
class GradStudent(Student):
    def __init__(self, name, thesis):
        super().__init__(name)
        self.thesis = thesis
    def info(self):
        return f"{self.name}: {self.thesis}"
parts = input().split()
print(GradStudent(parts[0], parts[1]).info())