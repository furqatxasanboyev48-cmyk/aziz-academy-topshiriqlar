from itertools import zip_longest
a = input().strip()
b = input().strip()
c = input().strip()
if not a or not b or not c:
    print("BAD")
else:
    print(" ".join("({},{},{})".format(x, y, z) for x, y, z in zip_longest(a, b, c, fillvalue="-")))