s  = input()
balance = 0
valid = True
for ch in s:
    if ch == "(":
        balance += 1
    elif ch == ")":
        balance -= 1
    if balance < 0:
        valid = False
        break
if balance == 0 and valid:
    print("ha")
else:
    print("yo'q")