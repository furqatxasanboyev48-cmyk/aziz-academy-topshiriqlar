class Uch:
    def __init__(self, x):
        self.x = x 
    def __enter__(self):
        return self.x * 3
    def __exit__(self, *a):
        pass
with Uch(int(input())) as v:
    print(v)