# # question 1
# class Menuitem:
#     name = None
#     price = None
    
#     def describe (self):
#         print (f"Item: {self.name} | Price: {self.price}$")


# item1 = Menuitem()
# # item1.name = "Espresso"
# # item1.price = 3.5
# # item1.describe()

# # # question 2
# # class Costomer:
# #     name = None
# #     favorite_drink = None
    
# #     def greet(self):
# #         print (f" Hi! I am {self.name} and i would like a {self.favorite_drink}")

# # costomer1 = Costomer()
# # costomer1.name = "Alice"
# # costomer1.favorite_drink = "Latte"
# # costomer1.greet()

# # # question 3

# # class Menuitem:
# #     def __init__(self, name, price):
# #         self.name = name
# #         self.price = price

# #     def describe (self):
# #         print (f"Item: {self.name} | Price: {self.price}$")

# # item1 = Menuitem("Latte", 4.5)
# # item2 = Menuitem("Croissant", 2.0)
# # item3 = Menuitem("cold Brew", 5.0)

# # item1.describe()
# # item2.describe()
# # item3.describe()

# # # question 4
# # class Costomer:
# #     def __init__(self, name, balance):
# #         self.name = name
# #         self.balance = balance

# #     def can_afford (self, price):
# #         if price > self.balance:
# #             return False
# #         return True

# # costomer1 = Costomer("Bob", 10.0)
# # print(costomer1.can_afford(8.0))
# # print(costomer1.can_afford(12.0))

# # # question 5
# # class Menuitem:
# #     def __init__(self, name, price, in_stock):
# #         self.name = name
# #         self.price = price
# #         self.in_stock = in_stock
    
# #     def sell(self):
# #         self.in_stock = False
    
# #     def restock(self):
# #         self.in_stock = True
    
# #     def status (self):
# #         if self.in_stock:
# #             print(f" {self.name} is in stock ")
# #         else:
# #             print (f"{self.name} isn't in stock")

# # item1 = Menuitem ("Muffin", 2.5, True)
# # item1.status()
# # item1.sell()
# # item1.status()
# # item1.restock()
# # item1.status()

# # # question 6
# # class CoffeeShop:
# #     def __init__(self, name, city, capacity:int):
# #         self.name= name
# #         self.city = city
# #         self.capacity = capacity

# #     def open_shop (self):
# #         print (f" {self.name} is now open in {self.city}! Capacity: {self.capacity}")

# #     def close_shop (self):
# #         print (f"{self.name} is now closed. See you tomorrow!")

# # shop1 = CoffeeShop("Brew House", "Tel Aviv", 40)
# # shop1.open_shop()
# # shop1.close_shop()


# # # question 7 
# # class Menuitem:
# #     def __init__(self, name, price):
# #             self.name = name
# #             self.price = price
# #             self.order_count = 0

# #     def order(self):
# #         self.order_count += 1
# #         print (f"{self.name} ordered. Total orders: {self.order_count}")

# # item1 = Menuitem("Cappuccino", 4.0) 
# # item1.order()
# # item1.order()
# # item1.order()
        

# # question 8
# class Order:
#     def __init__(self, costomer_name, items: list):
#         self.costomer_name = costomer_name
#         self.items = items
    
#     def item_count (self):
#         return len(self.items)
    
#     def print_order(self):
#         print (f"order for: {self.costomer_name}")
#         print (f"Items: {self.item_count()}")
#         for item in self.items:
#             print (f"- {item}")


# order1 = Order("Dana", ["Latte", "Croissant", "OJ"])
# order1.print_order()


# # qustion 9
# class Create_Barista:
    
#     def __init__(self,name, speciality):
#         self.name = name
#         self.speciality = speciality
#         self.dinks_made = 0
    
#     def make_drinks (self, drink_name):
#         print (f"{self.name} made a {drink_name}")
#         self.dinks_made += 1
    
#     def is_specialty(self, drink_name):
#         if drink_name == self.speciality:
#             return True
    
#     def shift_summary(self):
#         print (f"{self.name} made {self.dinks_made} drinks today")

# barista1 = Create_Barista("Yossi", "Espresso")
# barista1.make_drinks ("coca cola")
# barista1.make_drinks ("pepsi")
# barista1.make_drinks ("wine")
# barista1.make_drinks ("lemon juice")
# print (barista1.is_specialty("Espresso"))
# barista1.shift_summary()


# question 10
class Receipt: 
    def __init__ (self, tax_rate):
        self.tax_rate = tax_rate
        self.items = []

        
    def add_item(self, name, price):
        self.items.append((name,price))

    def subtotal(self):
        sum = 0
        for item in self.items:
            price = item[1]
            sum += price
        return sum
    
    def tax_amount(self):
        return self.subtotal() * self.tax_rate
    
    def total(self):
        return self.subtotal() + self.tax_amount()
    
    def print_receipt(self):
        for item in self.items:
            print (f"- {item[0]}: {item[1]}$")
        print (f"Subtotal: {self.subtotal()}$")
        print (f"Tax({int(self.tax_rate * 100)}%): {self.tax_amount()}$")
        print (f"Total: {self.total()}$")

receipt1 = Receipt (0.17)
receipt1.add_item("Latte", 4.5)
receipt1.add_item("Croissant", 2.0)
receipt1.add_item("Water", 1.5)
receipt1.print_receipt()


    



    


    
