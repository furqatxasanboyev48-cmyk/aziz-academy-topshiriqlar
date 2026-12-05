def reverse_chars(s):
    for ch in reversed(s):
        yield ch 
s = input().strip()
if not s:
    print("BAD")
else:
    print(" ".join(reverse_chars(s)))