p = input()
try:
    if len(p) < 6:
        raise ValueError("qisqa")
    has_digit = False
    for ch in p:
        if ch.isdigit():
            has_digit = True
    if not has_digit:
        raise ValueError("raqam yoq")
    print("kuchli")
except ValueError as e:
    print(e)