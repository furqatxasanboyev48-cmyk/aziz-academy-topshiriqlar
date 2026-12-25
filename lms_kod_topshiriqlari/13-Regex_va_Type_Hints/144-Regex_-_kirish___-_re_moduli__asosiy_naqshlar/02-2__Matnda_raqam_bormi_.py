import re 
s = input()
print("Ha" if re.search(r"\d", s) else "Yo'q")