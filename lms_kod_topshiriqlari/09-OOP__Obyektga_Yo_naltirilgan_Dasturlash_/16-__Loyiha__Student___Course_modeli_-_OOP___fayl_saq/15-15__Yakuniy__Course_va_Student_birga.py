class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
class Course:
    def __init__(self):
        self.students = []
    def enroll(self, s):
        self.students.append(s)
    def average(self):
        return sum(s.grade for s in self.students) // len(self.students)
    def best(self):
        return max(self.students, key=lambda s: s.grade).name
import sys
data = sys.stdin.read().split("\n")
n = int(data[0])
c = Course()
for i in range(1, n + 1):
    name, grade = data[i].split()
    c.enroll(Student(name, int(grade)))
print(c.average(), c.best())    