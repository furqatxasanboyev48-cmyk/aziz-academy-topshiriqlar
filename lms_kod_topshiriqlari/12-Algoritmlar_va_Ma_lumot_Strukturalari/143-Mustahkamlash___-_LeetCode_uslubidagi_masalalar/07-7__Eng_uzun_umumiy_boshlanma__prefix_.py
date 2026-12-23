words = input().split()
pref = words[0]
for w in words[1:]:
    while not w.startswith(pref):
         pref = pref[:-1]
print(pref)