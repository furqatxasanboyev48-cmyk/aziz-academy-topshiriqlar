n = int(input())
data = []
for _ in range(n):
    parts = input().split()
    name = parts[0]
    grade = int(parts[1])
    data.append((name, grade))
data.sort(key=lambda x: (-x[1], x[0]))
for name, grade in data:
    print(name, grade)