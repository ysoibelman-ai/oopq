
# question 1
class Menuitem:
    def __init__(self,name,price,category):
        
        pass



# question 8
class Menuitem():
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Combo ():
    def __init__(self, name, items: list, discount:float):
        self.name = name
        self.items = items
        self.discount = discount
    
    def original_price (self):
        sum  = 0
        for item in self.items:
            sum += item.price
        return sum
    
    def combo_price(self):
        return self.original_price() * (1-self.discount)
    
    def savings (self):
        return self.original_price() - self.combo_price()
    
    def describe (self):
        print (f"{self.name} | Original: {self.original_price}$ | Combo: {self.combo_price}$ | Savings: {self.savings}$")
    




# question 9
# class Menuitem:
#     def __init__(self, name,price, category):
#         self.name = name
#         self.price = price
#         self.category = category
    
# class Menu:
#     def init__ (self):
#          self.items = []

#     def add_item(self,item):
#        self.items.append(item) 
    
#     def find_by_name(self,name):
#         if name in self.items:
#             return name
        
#     def filter_by_category (self, category):
#         matching_items = filter (lambda item: item.category == category , slef.items)
    
#     def cheapest (self):
#         cheapest = self.items[0]
#         for item in range (1, len (self.items) -1):
#             if item.price > cheapest.price:
#                 cheapest = item
#         return cheapest
           
#     def most_expensive (self):
#         expensive = self.items[0]
#         for item in range (1, len (self.items) -1):
#             if item.price < expensive.price:
#                 expensive = item
#         return expensive
    
#     def average_price (self):
#         sum = 0
#         for item in self.items:
#             sum += item.price
#         return sum / len(self.items)
    
# my_menu = Menu()
# item1 = Menuitem("h",1,"a")
# item2 = Menuitem("g",2,"z")
# item3 = Menuitem("g",3,"q")
# item4 = Menuitem("g",4,"w")
# item5 = Menuitem("g",5,"r")
# my_menu.add_item(item1)
# my_menu.add_item(item2)
# my_menu.add_item(item3)
# my_menu.add_item(item4)
# my_menu.add_item(item5)


    

    

# # question 10
# class Table:
#     def __init__(self,table_number,seats):
#         self.table_number = table_number
#         self.seats = seats
#         self.is_occupied = False
#         self.current_order = None
    
#     def seat_customers (self,count):
#         if self.is_occupied == False and self.seats >= count:
#             self.is_occupied = True
#         else:
#             print (" you cannot be seated at this table")
        
#     def take_order (self, order_text):
#         if self.is_occupied == True:
#             self.current_order = order_text
#         else:
#             print ("no customers seated")
    
#     def bill_out (self):
#         print (f"your order is: {self.current_order}")
#         self.is_occupied = False
#         self.current_order = None
    
#     def status (self):
#         print (f"Table number: {self.table_number}\nSeats: {self.seats}\nIs occupied: {self.is_occupied}\nCurrent Order: {self.current_order}")
    
# table1 = Table(3,4)
# table1.seat_customers(3)
# table1.take_order("2 Lattes")
# table1.bill_out()
# table1.seat_customers(5)
