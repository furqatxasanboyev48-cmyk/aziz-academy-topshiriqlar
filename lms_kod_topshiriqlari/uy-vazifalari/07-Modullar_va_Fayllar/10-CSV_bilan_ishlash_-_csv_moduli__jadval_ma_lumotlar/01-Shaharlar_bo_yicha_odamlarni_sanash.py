import csv
n = int(input())
rows = [input() for _ in range(n)]
reader = list(csv.reader(rows))
counts = {}
for r in reader[1:]:
    city = r[1]
    counts[city] = counts.get(city, 0) + 1
for city in sorted(counts):
    print(city + ": " + str(counts[city]))