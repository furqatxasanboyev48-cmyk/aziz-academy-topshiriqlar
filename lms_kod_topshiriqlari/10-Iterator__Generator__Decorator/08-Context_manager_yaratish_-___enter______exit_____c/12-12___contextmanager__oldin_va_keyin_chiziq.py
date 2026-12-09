from contextlib import contextmanager
@contextmanager
def rom():
    print("---")
    yield
    print("---")
with rom():
    print(input())