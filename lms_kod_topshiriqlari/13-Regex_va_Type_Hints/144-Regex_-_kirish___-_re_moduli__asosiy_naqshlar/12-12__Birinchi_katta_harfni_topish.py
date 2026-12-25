import re 
s = input()
print(re.search(r"[A-Z]", s).group())