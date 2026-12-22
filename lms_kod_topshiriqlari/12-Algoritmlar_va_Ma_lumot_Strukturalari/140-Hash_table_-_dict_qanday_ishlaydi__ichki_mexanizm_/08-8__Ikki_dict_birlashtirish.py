def parse(line):
    p = line.split()
    d = {}
    for i in range(0, len(p), 2):
        d[p[i]] = p[i + 1]
    return d 
d1 = parse(input())
d2 = parse(input())
d1.update(d2)
print(*sorted(d1.keys()))