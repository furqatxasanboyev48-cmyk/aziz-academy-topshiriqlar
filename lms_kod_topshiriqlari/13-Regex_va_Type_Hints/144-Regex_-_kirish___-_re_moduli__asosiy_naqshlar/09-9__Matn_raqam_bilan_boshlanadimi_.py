import re 
s = input()
print("Ha" if re.match(r"\d", s) else "Yo'q")