from collections import deque
q = deque(input().split())
k = int(input())
last = None
for _ in range(k):
    last = q.popleft()
    q.append(last)
print(last)