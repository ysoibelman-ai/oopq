# question 1
class Menuitem:
    name = None
    price = None
    
    def describe (self):
        print (f"Item: {self.name} | Price: {self.price}$")


item1 = Menuitem()
item1.name = "Espresso"
item1.price = 3.5
item1.describe()

# question 2
class Costomer:
    name = None
    favorite_drink = None
    
    def greet(self):
        print (f" Hi! I am {self.name} and i would like a {self.favorite_drink}")

costomer1 = Costomer()
costomer1.name = "Alice"
costomer1.favorite_drink = "Latte"
costomer1.greet()

# question 3

class Menuitem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe (self):
        print (f"Item: {self.name} | Price: {self.price}$")

item1 = Menuitem("Latte", 4.5)
item2 = Menuitem("Croissant", 2.0)
item3 = Menuitem("cold Brew", 5.0)

item1.describe()
item2.describe()
item3.describe()

        


class Teacher:
    def __init__(self, name, age, yoe):
        self.name = name
        self.age = age
        self.yoe = yoe

    def print_details(self):
        print (f"Name: {self.name} | Age: {self.age} | Years of Experience: {self.yoe}")


class Student:
    def __init__(self, name, age, loc):
        self.name = name
        self.age = age
        self.loc = loc

    def print_details(self):
        print (f"Name: {self.name} | Age: {self.age} | List of Classes: {self.loc}")

    def say_name (self):
        print (self.name)
