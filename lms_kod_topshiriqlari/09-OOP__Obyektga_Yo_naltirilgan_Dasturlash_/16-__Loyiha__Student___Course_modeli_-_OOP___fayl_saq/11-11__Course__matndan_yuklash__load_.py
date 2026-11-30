class Course:
    def __init__(self):
        self.students = []
    def load(self, text):
        self.students = text.split(",")
    def count(self):
        return len(self.students)
c = Course()
c.load(input())
print(c.count())