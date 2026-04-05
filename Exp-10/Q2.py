class addition:
    def _init_(self, d1, d2):
        self.d1 = d1
        self.d2 = d2
    def add(self):
        add = self.d1 + self.d2
        return add
    
class substraction:
    def _init_(self, d1, d2):
        self.d1 = d1
        self.d2 = d2
    def sub(self):
        sub = self.d1 - self.d2
        return sub        
class multiplication:
    def _init_(self, d1, d2):
        self.d1 = d1
        self.d2 = d2
    def mul(self):
        mul = self.d1 * self.d2
        return mul
        
class division:
    def __init__(self, d1, d2):
        self.d1 = d1
        self.d2 = d2 
    def div(self):
        return self.d1 / self.d2
    
a = addition(10, 20)
print("Addition:", a.add())
s = substraction(10, 20)
print("Substraction:", s.sub())
m = multiplication(10, 20)
print("Multiplication:", m.mul())
d = division(10, 20)
print("Division:", d.div())