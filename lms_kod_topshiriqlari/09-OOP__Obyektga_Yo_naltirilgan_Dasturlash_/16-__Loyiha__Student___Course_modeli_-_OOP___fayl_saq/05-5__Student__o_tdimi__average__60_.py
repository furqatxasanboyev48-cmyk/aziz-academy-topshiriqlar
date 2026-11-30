class Student:
    def __init__(self, grades):
        self.grades = grades 
    def passed(self):
        avg = sum(self.grades) // len(self.grades)
        return "O'tdi" if avg >= 60 else "Yiqildi"
gs = list(map(int, input().split()))
print(Student(gs).passed())