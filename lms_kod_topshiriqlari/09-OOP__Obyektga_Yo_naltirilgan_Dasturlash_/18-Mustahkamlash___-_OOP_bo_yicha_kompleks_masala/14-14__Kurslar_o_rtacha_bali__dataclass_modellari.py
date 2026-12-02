from dataclasses import dataclass, field
@dataclass
class Student:
    name: str 
    course: str 
    score: int 
@dataclass
class Course:
    name: str 
    scores: list = field(default_factory=list)
    def average(self):
        return sum(self.scores) // len(self.scores)
try:
    n = int(input().strip())
    if n < 0:
        raise ValueError
    courses = {}
    for _ in range(n):
        parts = input().split()
        if len(parts) != 3:
            continue
        try:
            score = int(parts[2])
        except ValueError:
            continue
        if not parts[0] or not parts[1] or not 0 <= score <= 100:
            continue
        student = Student(parts[0], parts[1], score)
        courses.setdefault(student.course, Course(student.course)).scores.append(student.score)
    best = None
    for course in courses.values():
        if best is None or course.average() > best.average():
            best = course 
    print(f"{best.name} {best.average()}" if best else "NONE")  
except ValueError:
    print("BAD")
            
        
    