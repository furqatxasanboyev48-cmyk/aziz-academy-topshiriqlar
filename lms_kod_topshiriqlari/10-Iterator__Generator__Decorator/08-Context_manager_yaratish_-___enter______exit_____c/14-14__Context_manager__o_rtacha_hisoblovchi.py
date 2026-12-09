class Ortacha:
    def __enter__(self):
        self.data = []
        return self.data
    def __exit__(self, *a):
        print(sum(self.data) // len(self.data))
nums = list(map(int, input().split()))
with Ortacha() as box:
    box.extend(nums)
    