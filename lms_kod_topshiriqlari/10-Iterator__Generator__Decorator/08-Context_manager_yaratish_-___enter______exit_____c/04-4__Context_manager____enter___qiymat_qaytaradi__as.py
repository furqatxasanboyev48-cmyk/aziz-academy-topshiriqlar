class Ikki:
    def __init__(self, x):
        self.x = x 
    def __enter__(self):
        return self.x * 2
    def __exit__(self, *a):
        pass
with Ikki(int(input())) as v:
    print(v)