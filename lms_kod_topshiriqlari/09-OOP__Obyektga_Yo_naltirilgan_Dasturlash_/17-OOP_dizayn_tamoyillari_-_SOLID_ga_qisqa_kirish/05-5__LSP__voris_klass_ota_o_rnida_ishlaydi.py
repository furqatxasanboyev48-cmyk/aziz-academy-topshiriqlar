class Bird:
    def move(self):
        return "yuribdi"
class Sparrow(Bird):
    def move(self):
        return "uchyapti"
def describe(bird):
    return bird.move()
t = input().strip()
b = Sparrow() if t == "sparrow" else Bird()
print(describe(b))