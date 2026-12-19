def msort(a):
    if len(a) <= 1:
        return a 
    mid = len(a) // 2
    l = msort(a[:mid])
    r = msort(a[mid:])
    res = []
    i = j = 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]:
            res.append(l[i])
            i += 1
        else:
            res.append(r[j])
            j += 1
    res += l[i:]
    res += r[j:]
    return res 
a = list(map(int, input().split()))
print(*msort(a))