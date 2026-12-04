class CharIter:
    def __init__(self, s):
        self.s = s 
        self.i = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.i >= len(self.s):
            raise StopIteration
        ch = self.s[self.i]
        self.i += 1
        return ch 
s = input().strip()
if not s:
    print("BAD")
else:
    print(" ".join(CharIter(s)))