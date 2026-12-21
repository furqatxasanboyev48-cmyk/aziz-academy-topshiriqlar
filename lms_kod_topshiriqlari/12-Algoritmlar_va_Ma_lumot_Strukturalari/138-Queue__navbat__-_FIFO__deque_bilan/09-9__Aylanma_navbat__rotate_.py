from collections import deque
q = deque(input().split())
q.rotate(-1)
print(*q)