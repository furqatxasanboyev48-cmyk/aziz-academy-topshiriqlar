import re 
s = input()
print(re.search(r"[aeiou]", s).group())