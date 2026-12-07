def jamlovchi():
    total = 0
    def qosh(x):
        nonlocal total
        total += x 
        return total
    return qosh
nums = list(map(int, input().split()))
acc = jamlovchi()
print(' '.join(str(acc(x)) for x in nums))