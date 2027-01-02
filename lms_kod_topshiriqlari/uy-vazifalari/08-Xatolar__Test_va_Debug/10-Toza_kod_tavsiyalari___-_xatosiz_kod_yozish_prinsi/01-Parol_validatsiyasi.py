s = input()
has_digit = False
has_letter = False
for ch in s:
    if ch.isdigit():
        has_digit  = True
    if ch.isalpha():
        has_letter = True
if len(s) >= 6 and has_digit and has_letter:
    print("ok")
else:
    print("xato")