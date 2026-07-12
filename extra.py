
# question 1
class Menuitem:
    def __init__(self,name,price,category):
        self.name = name
        self.price = price
        self.category = category

    def is_drink (self):
        if "drink" in self.category:
            return True
    
    def is_cheap (self, limit):
        if self.price <limit:
            return True
        
# question 2
class Customer:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.points = 0
    
    def purchase (self,item_name,price):
        if price <= self.balance:
            balance -= price
            self.points += 10
        else:
            print (f"not enough balance for {self.name}")
    
    def redeem (self):
        if self.points >= 50:
            self.balance += 5
            self.points = 0
    def status (self):
        print (f"Name: {self.name} | Balance: {self.balance}$ | Points {self.points}")

# question 3
class Order:
    def __init__  (self, customer_name, items: list):
        self.customer_name = customer_name
        self.items = items

    def total_prep_time (self):
        sum = 0
        for item in self.items:
            sum += item [1]
        return sum
    
    def ready_by(self, minutes):
        if self.total_prep_time() <= minutes:
            return True
        
    def print_order(self):
        for item in self.items:
            print (f"item name: {item[0]} | prep time: {item[1]}")
    
    def slowest_item (self):
        max_item, max_prep_time = self.items[0]
        for item in range (1, len(self.items)-1):
            if item [1] > max_prep_time:
                max_prep_time = item[1]
                max_item = item[0]

        return max_item
    
# quesion 4
class CoffeShop:
    def __init__(self, name):
        self.name = name
        self.revenue = 0.0
    def sell (self,item_name,price):
        self.revenue += price
        print"confirmed, you solled a {item_name}")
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
