fayllar = input().split()
print(' '.join(f for f in fayllar if not f.endswith('.pyc')))