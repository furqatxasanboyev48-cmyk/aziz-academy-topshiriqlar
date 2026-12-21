queue = input().split()
k = int(input())
for _ in range(k):
    queue.pop(0)
print(queue[0])