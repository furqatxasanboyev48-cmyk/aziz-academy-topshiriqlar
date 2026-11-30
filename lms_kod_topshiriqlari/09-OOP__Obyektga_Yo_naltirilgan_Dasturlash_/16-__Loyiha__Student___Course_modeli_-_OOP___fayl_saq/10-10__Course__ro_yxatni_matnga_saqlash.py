class Course:
    def __init__(self):
        self.students = []
    def enroll(self, name):
        self.students.append(name)
    def save(self):
        return ",".join(self.students)
names = input().split()
c = Course()
for n in names:
    c.enroll(n)
print(c.save())    