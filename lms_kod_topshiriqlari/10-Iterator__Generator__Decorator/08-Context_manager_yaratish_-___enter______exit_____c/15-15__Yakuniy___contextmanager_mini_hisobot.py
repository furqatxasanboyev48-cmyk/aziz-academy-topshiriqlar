from contextlib import contextmanager
@contextmanager
def hisobot(nums):
    yield
    print("soni:", len(nums))
    print("yigindi:", sum(nums))
    print("maks:", max(nums))
data = list(map(int, input().split()))
with hisobot(data):
    pass
