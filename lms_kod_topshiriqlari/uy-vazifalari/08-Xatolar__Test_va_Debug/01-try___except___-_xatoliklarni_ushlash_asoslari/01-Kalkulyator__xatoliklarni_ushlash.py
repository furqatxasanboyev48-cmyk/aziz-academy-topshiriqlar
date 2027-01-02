parts = input().split()
a_s = parts[0]
op = parts[1]
b_s = parts[2]
try:
    a = int(a_s)
    b = int(b_s)
    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print(a // b)
except ValueError:
    print("notogri son")
except ZeroDivisionError:
    print("nolga bolish xatosi")