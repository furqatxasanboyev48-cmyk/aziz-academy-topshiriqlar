class Calculator:
    def add(self, a, b):
        return a + b 
a, b = map(int, input().split())    
print(Calculator().add(a, b))