upstream = input().split()
fork = input().split()
print(' '.join(c for c in fork if c not in upstream))