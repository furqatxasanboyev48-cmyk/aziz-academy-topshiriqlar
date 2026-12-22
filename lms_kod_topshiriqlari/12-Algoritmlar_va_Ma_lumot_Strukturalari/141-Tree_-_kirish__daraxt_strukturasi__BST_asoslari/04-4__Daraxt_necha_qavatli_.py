n = int(input())
h = 0
nodes = 1
total = 0
while total < n:
    total += nodes
    nodes *= 2
    h += 1
print(h)