a = list(map(int, input().split()))
t = int(input())
ans = '-1'
found = False
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] + a[j] == t:
            ans = f"{i} {j}"
            found = True
            break
    if found:
        break
print(ans)