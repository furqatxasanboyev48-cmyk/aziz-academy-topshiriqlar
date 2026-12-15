fayllar = input().split()
print(sum(1 for f in fayllar if f.endswith('.pyc')))