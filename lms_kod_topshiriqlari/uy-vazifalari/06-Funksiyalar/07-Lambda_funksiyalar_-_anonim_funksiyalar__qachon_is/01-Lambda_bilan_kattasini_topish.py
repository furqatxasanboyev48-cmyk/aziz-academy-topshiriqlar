katta = lambda a, b: a if a > b else b 
a, b = input().split()
print(katta(int(a), int(b)))