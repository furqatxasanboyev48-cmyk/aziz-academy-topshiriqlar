from contextlib import contextmanager
@contextmanager
def yigindi(nums):
    yield
    print(sum(nums))
data = list(map(int, input().split()))
with yigindi(data):
    pass