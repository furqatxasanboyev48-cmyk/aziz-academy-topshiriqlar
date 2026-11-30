class Student:
    def __init__(self, name, grade):
        self.name = name 
        self.grade = grade 
class Course:
    def __init__(self):
        self.students = []
    def add(self, s):
        self.students.append(s)
    def best(self):
        return max(self.students, key=lambda s: s.grade).name
parts = input().split()
c = Course()
for i in range(0, len(parts), 2):
    c.add(Student(parts[i], int(parts[i + 1])))
print(c.best())            