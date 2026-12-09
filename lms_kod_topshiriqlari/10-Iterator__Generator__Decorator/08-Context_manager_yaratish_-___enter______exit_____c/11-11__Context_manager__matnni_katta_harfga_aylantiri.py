class Buyuk:
    def __enter__(self):
        self.words = []
        return self
    def add(self, w):
        self.words.append(w.upper())
    def __exit__(self, *a):
        print(' '.join(self.words))
with Buyuk() as b:
    for w in input().split():
        b.add(w)