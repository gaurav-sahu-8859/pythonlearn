# # two types of relation inheritance:
# 1) has-a relation
# 2) is-a relation



class vehical:
    def __init__(self,name,model):
        self.name=name
        self.model=model

    def __str__(self):
        return f"name:{self.name},\nmodel:{self.model}"

class car(vehical):
    def __init__(self,name,model,price,e):#e is object of engine class
        super().__init__(name,model)
        self.price=price
        self.engine=e#has-a relation

    def __str__(self):
        return f"{super().__str__()},\nprice:{self.price}"

class engine:
    def __init__(self,capacity,fueltype):
        self.capacity=capacity
        self.fueltype=fueltype

    def __str__(self):
        return f"capacity:{self.capacity},\nfueltype:{self.fueltype}"

e=engine(2000,"petrol")
c=car("bmw","x5",50000,e)
c=car("bmw","x5",50000,engine(2000,"petrol"))