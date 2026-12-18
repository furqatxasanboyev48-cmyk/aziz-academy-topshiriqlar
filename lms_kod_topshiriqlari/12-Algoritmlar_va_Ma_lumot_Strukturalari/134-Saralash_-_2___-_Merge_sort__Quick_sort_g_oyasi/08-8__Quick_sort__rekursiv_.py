def qsort(a):
    if len(a) <= 1:
        return a 
    pivot = a[0]
    kichik = [x for x in a[1:] if x < pivot]
    katta = [x for x in a[1:] if x >= pivot]
    return qsort(kichik) + [pivot] + qsort(katta)
a = list(map(int, input().split()))
print(*qsort(a))