class Student:
    def __init__(self):
        self.grades = []
    def add_grade(self, g):
        self.grades.append(g)
    def average(self):
        return sum(self.grades) // len(self.grades)
gs = list(map(int, input().split()))    
s = Student()
for g in gs:
    s.add_grade(g)
print(s.average())
        