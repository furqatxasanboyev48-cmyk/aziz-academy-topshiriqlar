class Course:
    def __init__(self, name, lessons):
        self.name = name 
        self.lessons = lessons
    def info(self):
        return f"{self.name}: {self.lessons} dars"
parts = input().split()
print(Course(parts[0], int(parts[1])).info())