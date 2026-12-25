import re 
s = input()
print("Bor" if re.search(r"python", s) else "Yo'q")