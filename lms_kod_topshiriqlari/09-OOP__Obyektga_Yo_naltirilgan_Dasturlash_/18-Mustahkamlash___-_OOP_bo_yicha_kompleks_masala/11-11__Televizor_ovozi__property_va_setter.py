class Televizor:
    def __init__(self, ovoz):
        self._ovoz = ovoz
    @property
    def ovoz(self):
        return self._ovoz
    @ovoz.setter
    def ovoz(self, qiymat):
        if 0 <= qiymat <= 100:
            self._ovoz = qiymat
tv = Televizor(int(input()))
n = int(input())
for _ in range(n):
    tv.ovoz = int(input())
print(f"Ovoz: {tv.ovoz}")