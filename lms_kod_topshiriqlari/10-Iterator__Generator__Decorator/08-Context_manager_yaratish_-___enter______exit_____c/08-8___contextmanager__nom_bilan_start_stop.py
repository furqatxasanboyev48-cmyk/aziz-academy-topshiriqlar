from contextlib import contextmanager
@contextmanager
def ish(nom):
    print("start", nom)
    yield 
    print("stop", nom)
with ish(input()):
    pass