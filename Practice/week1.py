from dataclasses import dataclass


# car is class and pass indecates that currently this class is empty and we will add functionality to it later
# INIT initialize object
# repr represents the object in a string format

class Part:
    
    def __init__(self, name=None, price=0.0, quantity=0):
        self.name = name
        self.price = price
        self.quantity = quantity


    def __repr__(self):
        return f"Part Name {self.name}, Price: {self.price}, Quantity: {self.quantity}"

class MachanicalPart(Part):
    def __init__(self, name=None, price=0.0, quantity=0, material=None):
        super().__init__(name, price, quantity)
        self.material = material


    def __repr__(self):
        return f"Part Name {self.name}, Price: {self.price}, Quantity: {self.quantity}, Material: {self.material}"

part1 = Part("Engine", 2500.0, 1)
part2 = Part("Brakes", 500.0, 2)

#print(type(part1))  #<class '__main__.Part'>
#print(type(part2))  #<class '__main__.Part'>

print(part1)  # Part Name Engine, Price: 2500.0, Quantity: 1

bolt = MachanicalPart("Bolt", 0.5, 100, "Steel")
print(bolt)  # Part Name Bolt, Price: 0.5, Quantity: 100, Material: Steel




#4#. @dataclass and @property (10 minutes)
#These two concepts are especially useful when working with PLM data.

#A. @dataclass
#A dataclass reduces the amount of code required to create classes that primarily store data.


@dataclass
class Bike:
    name : str
    price : float
    quantity : int = 1  # Default value for quantity is set to 1

    @property
    def total_price(self):
        return self.price * self.quantity

bmw = Bike("BMW", 10000.0)
print(bmw)  # Bike(name='BMW', price=10000.0)
print(bmw.total_price)  # 10000.0 if i dont't written property then i need to call like fucntion but now i call it like property


# 1st day workshop
@dataclass
class Part1:
    part_number:str
    name: str
    quantity: int   # Default value for quantity is set to 1
    unit_cost : float

    @property
    def total_cost(self):
        return self.unit_cost * self.quantity

@dataclass
class BOM:

    parts = list[Part1]

    def __init__(self):
        self.parts = []

    def add_part(self, part: Part1):
        self.parts.append(part)

    def total_cost(self):
        return sum(part.total_cost for part in self.parts)

    def __repr__(self):
        return f"BOM with {len(self.parts)} parts, Total Cost: {self.total_cost()}"
    def find(self, part_number):
        for part in self.parts:
            if part.part_number == part_number:
                return part
        return None


part1 = Part1("P001", "Frame", 1, 5000)
part2 = Part1("P002", "Wheel", 2, 1500)
part3 = Part1("P003", "Brake", 2, 500)
part4 = Part1   ("P004", "Seat", 1, 800)

bom = BOM()

bom.add_part(part1)
bom.add_part(part2)
bom.add_part(part3)
bom.add_part(part4)
print("Total BOM Cost:", bom.total_cost())

result = bom.find("P002")

if result:
    print(result)
else:
    print("Part not found")