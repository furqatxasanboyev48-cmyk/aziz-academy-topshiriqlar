try:
    r = int(input())
    c = int(input())
    if r < 0 or c < 0:
        raise ValueError
    matrix = [[int(input()) for _ in range(c)] for _ in range(r)]
except ValueError:
    print("BAD")
else:
    print(sum(sum(x for x in row) for row in matrix))