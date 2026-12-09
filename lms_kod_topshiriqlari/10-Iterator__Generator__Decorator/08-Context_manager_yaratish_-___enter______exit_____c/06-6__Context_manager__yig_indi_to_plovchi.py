class Yigindi:
    def __enter__(self):
        self.data = []
        return self.data
    def __exit__(self, *a):
        print(sum(self.data))
nums = list(map(int, input().split()))
with Yigindi() as box:
    for n in nums:
        box.append(n)