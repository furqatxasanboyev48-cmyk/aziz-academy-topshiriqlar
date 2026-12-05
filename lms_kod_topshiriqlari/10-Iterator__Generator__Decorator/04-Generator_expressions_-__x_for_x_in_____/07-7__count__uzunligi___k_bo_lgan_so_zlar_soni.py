try:
    n = int(input())
    if n < 0:
        raise ValueError
    words = []
    for _ in range(n):
        w = input().strip()
        if not w:
            raise ValueError
        words.append(w)
    k = int(input())
    if k < 0:
        raise ValueError
except ValueError:
    print("BAD")
else:
    print(sum(1 for w in words if len(w) >= k))