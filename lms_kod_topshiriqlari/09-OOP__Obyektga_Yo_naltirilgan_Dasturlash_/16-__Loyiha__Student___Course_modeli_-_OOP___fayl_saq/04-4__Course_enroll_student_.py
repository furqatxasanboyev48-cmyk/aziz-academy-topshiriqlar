class Student:
    def __init__(self, name):
        self.name = name
class Course:
    def __init__(self):
        self.students = []
    def enroll(self, s):
        self.students.append(s)
    def count(self):
        return len(self.students)
names = input().split()
c = Course()
for n in names:
    c.enroll(Student(n))
print(c.count())