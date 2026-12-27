def palindrommi(s):
    return s == s[::-1]
s = input()
if palindrommi(s):
    print("ha")
else:
    print("yoq")