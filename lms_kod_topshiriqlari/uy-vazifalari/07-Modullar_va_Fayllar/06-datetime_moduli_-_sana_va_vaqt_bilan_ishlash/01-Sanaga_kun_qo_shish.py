from datetime import date, timedelta
y, m, d = map(int, input().split())
n = int(input())
print((date(y,m,d) + timedelta(days=n)).isoformat())