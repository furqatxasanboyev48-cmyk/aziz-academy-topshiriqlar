def hisoblagich():
    son = 0
    def keyingi():
        nonlocal son
        son += 1
        return son
    return keyingi
n = int(input())
c = hisoblagich()
for _ in range(n):
    print(c())
    
        