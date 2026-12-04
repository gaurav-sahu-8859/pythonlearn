# # types of inheritance
# 1) single inheritance                   t
# 2) multi-level inheritance              t
# 3) multiple inheritance                 t
# 4) hierarchical inheritance             t
# 5) hybrid inheritance                   t       


class vehical:
    def __init__(self,name,model):
        self.name=name
        self.model=model

    def __str__(self):
        return f"name:{self.name},\nmodel:{self.model}"

class car(vehical):
    def __init__(self,name,model,price):
        super().__init__(name,model)
        self.price=price

    def __str__(self):
        return f"{super().__str__()},\nprice:{self.price}"

class plane(vehical):
    def __init__(self,name,model,capacity):
        super().__init__(name,model)
        self.capacity=capacity

    def __str__(self):
        return f"{super().__str__()},\ncapacity:{self.capacity}"

class flycar(car,plane):
    def __init__(self,name,model,price,capacity):
        car.__init__(self,name,model,price)
        plane.__init__(self,name,model,capacity)

    def __str__(self):
        return f"{car.__str__(self)},\n{plane.__str__(self)}"

class electriccar(car):
    def __init__(self,name,model,price,battery):
        super().__init__(name,model,price)
        self.battery=battery

    def __str__(self):
        return f"{super().__str__()},\nbattery:{self.battery}"

c=car("bmw","x5",50000)
e=electriccar("tesla","model s",80000,100)
p=plane("boeing","747",200)

print(c)
print("-------------------------")
print(e)
print("-------------------------")
print(p)

