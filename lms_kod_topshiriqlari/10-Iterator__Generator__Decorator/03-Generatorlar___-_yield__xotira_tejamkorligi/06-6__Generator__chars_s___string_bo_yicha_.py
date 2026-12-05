def chars(s):
    for ch in s:
        yield ch 
s = input().strip()
if not s:
    print("BAD")
else:
    print(" ".join(chars(s)))