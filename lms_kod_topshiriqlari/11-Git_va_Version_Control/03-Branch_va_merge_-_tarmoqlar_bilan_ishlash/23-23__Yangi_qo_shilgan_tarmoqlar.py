eski = input().split()
yangi = input().split()
print(' '.join(b for b in yangi if b not in eski))