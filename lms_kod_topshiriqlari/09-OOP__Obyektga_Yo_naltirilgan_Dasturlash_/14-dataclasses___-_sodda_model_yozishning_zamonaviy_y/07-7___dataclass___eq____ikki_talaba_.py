from dataclasses import dataclass
@dataclass
class Student:
    name: str 
    age: int 
s1 = input().split()
s2 = input().split()
print(Student(s1[0], int(s1[1])) == Student(s2[0], int(s2[1])))