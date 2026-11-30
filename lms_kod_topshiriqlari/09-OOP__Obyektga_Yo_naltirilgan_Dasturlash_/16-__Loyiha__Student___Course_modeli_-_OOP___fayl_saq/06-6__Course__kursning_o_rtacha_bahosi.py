class Student:
    def __init__(self, grade):
        self.grade = grade
class Course:
    def __init__(self):
        self.students = []
    def add(self, s):
        self.students.append(s)
    def avg(self):
        return sum(s.grade for s in self.students) // len(self.students)
gs = list(map(int, input().split()))
c = Course()
for g in gs:
    c.add(Student(g))
print(c.avg())