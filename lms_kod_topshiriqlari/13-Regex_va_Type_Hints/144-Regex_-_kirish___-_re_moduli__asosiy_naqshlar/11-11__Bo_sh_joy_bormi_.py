import re 
s = input()
print("Bor" if re.search(r"\s", s) else "Yo'q")

