import random
seed = int(input())
a, b = map(int, input().split())
random.seed(seed)
print(random.randint(a, b))