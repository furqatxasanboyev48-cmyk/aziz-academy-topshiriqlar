import re 
s = input()
print("Ha" if re.fullmatch(r"[a-zA-Z]+", s) else "Yo'q")