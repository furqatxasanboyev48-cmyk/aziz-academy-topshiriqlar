class Hisob:
    def __enter__(self):
        self.items = []
        return self
    def add(self, x):
        self.items.append(x)
    def __exit__(self, *a):
        print(len(self.items))
nums = input().split()
with Hisob() as h:
    for x in nums:
        h.add(x)
        