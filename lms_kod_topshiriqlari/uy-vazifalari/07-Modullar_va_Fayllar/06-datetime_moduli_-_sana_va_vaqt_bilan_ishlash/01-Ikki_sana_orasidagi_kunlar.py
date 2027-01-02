from datetime import date
y1, m1, d1 = map(int, input().split())
y2, m2, d2 = map(int, input().split())
print(abs((date(y2, m2, d2) - date(y1, m1, d1)).days))