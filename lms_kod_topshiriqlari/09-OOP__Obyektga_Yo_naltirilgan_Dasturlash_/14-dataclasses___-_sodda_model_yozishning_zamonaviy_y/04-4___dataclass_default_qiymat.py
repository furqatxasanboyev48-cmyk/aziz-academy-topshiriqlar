from dataclasses import dataclass 
@dataclass 
class Student:
    name: str 
    grade: int = 0 
print(Student(input()).grade)    