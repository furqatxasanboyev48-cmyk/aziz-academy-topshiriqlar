def sanagich(func):
    son = 0
    def wrapper(x):
        nonlocal son
        son += 1
        return str(son) + "-chaqiruv: " + str(func(x))
    return wrapper
@sanagich
def kvadrat(x):
    return x * x 
nums = list(map(int, input().split()))
for x in nums:
    print(kvadrat(x))