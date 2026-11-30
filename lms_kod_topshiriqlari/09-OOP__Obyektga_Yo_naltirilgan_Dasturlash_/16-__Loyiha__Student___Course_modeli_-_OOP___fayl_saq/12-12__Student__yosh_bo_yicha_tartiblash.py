class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age 
parts = input().split()
students = [Student(parts[i], int(parts[i + 1])) for i in range(0, len(parts), 2)]
students.sort(key=lambda s: s.age)    
print(' '.join(s.name for s in students))