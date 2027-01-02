import csv
n = int(input())
rows = [input() for _ in range(n)]
reader = list(csv.reader(rows))
ages = [int(r[1]) for r in reader[1:]]
total = sum(ages)
print(total)
print(round(total / len(ages), 2))