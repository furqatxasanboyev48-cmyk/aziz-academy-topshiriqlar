n = int(input())
words = []
for _ in range(n):
    words += input().split()
print(len(words))
print(len(set(words)))