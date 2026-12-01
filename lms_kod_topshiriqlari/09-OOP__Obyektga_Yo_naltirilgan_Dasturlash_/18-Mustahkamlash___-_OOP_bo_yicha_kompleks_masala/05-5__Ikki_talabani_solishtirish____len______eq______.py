class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score
    def __len__(self):
        return len(self.name)
    def __eq__(self, other):
        return self.score == other.score
    def __lt__(self, other):
        return self.score < other.score
try:
    name1 = input().strip()
    score1 = int(input().strip())
    name2 = input().strip()
    score2 = int(input().strip())
except ValueError:
    print("BAD")
else:
    if 0 <= score1 <= 100 and 0 <= score2 <= 100:
        s1, s2 = Student(name1, score1), Student(name2, score2)
        print(f"LEN1={len(s1)} LEN2={len(s2)}")
        if s1 == s2:
            print("EQ")
        elif s1 < s2:
            print("LT")
        else:
            print("GT")
    else:
        print("BAD")
            