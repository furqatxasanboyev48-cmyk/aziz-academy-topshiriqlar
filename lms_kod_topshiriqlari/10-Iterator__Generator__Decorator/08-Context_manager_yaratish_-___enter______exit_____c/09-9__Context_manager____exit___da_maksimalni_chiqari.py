class Eng:
    def __enter__(self):
        self.data = []
        return self.data
    def __exit__(self, *a):
        print(max(self.data))
nums = list(map(int, input().split()))
with Eng() as box:
    box.extend(nums)
    