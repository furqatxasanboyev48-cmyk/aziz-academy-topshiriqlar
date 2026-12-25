import re 
s = input()
print(re.search(r"[a-z]+", s).group())