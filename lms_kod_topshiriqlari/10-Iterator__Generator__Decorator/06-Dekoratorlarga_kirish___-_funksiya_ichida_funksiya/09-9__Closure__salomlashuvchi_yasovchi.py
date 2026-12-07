def make_greeter(greeting):
    def greet(name):
        return greeting + ", " + name + "!"
    return greet 
g = input()
n = input()
print(make_greeter(g)(n))