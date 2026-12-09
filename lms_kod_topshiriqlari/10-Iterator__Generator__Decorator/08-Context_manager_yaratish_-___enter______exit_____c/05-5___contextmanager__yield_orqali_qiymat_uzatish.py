from contextlib import contextmanager
@contextmanager
def bering(x):
    yield x * x 
with bering(int(input())) as v:
    print(v)