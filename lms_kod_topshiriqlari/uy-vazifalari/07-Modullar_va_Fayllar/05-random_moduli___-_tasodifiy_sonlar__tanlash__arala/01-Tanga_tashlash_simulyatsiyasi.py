import random
seed = int(input())
n = int(input())
random.seed(seed)
heads = 0
for _ in range(n):
    if random.randint(0, 1) == 1:
        heads += 1
print(heads, n - heads)