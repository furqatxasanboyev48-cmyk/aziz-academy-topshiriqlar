import random
seed = int(input())
n,k = map(int, input().split())
random.seed(seed)
result = random.sample(range(1, n + 1), k)
print(" ".join(map(str, result)))