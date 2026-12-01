class Person:
    def __init__(self, first, last, age):
        self.first = first
        self.last = last
        self.age = age
first = input().strip()
last = input().strip()
try:
    age = int(input().strip())
except ValueError:
    print("BAD")
else:
    if 0 <= age <= 120:
        p = Person(first, last, age)
        print(f"{p.first} {p.last} ({p.age})")
    else:
        print("BAD")
              
              