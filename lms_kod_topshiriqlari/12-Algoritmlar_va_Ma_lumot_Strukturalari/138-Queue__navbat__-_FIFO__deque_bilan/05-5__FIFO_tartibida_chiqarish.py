from collections import deque
q = deque(input().split())
res = []
while q:
    res.append(q.popleft())
print(*res)