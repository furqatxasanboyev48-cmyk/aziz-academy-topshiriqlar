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
except ValueError:
    print("BAD")
else:
    if not words:
        print("NONE")
    else:
        print(",".join(w.upper() for w in words))
        
