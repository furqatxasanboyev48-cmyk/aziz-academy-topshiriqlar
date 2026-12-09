from contextlib import contextmanager
@contextmanager
def manzil():
    print("boshlandi")
    yield
    print("tugadi")
with manzil():
    print(input())