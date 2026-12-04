# polymorphysm->many forms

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

class boat(vehical):
    def __init__(self,name,model,capacity):
        super().__init__(name,model)
        self.capacity=capacity

    def __str__(self):
        return f"{super().__str__()},\ncapacity:{self.capacity}"


c=car("bmw","x5",50000)
print(c)
print("-------------------------")
c=boat("yatch","luxury",200)
print(c)