import re 
s = input()
print(int(re.search(r"\d", s).group()) + 1)