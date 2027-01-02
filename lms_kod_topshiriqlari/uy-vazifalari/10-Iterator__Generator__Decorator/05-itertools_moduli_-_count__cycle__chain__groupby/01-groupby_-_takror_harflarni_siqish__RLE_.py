import itertools
s = input()
natija  = ""
for ch, guruh in itertools.groupby(s):
    natija += ch + str(len(list(guruh)))
print(natija)