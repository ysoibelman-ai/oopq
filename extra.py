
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
            if self.items[item] [1] > max_prep_time:
                max_prep_time = self.items[item][1]
                max_item =  self.items[item][0]

        return max_item
    
# quesion 4
class CoffeShop:
    def __init__(self, name):
        self.name = name
        self.revenue = 0.0
    def sell (self,item_name,price):
        self.revenue += price
        print(f"confirmed, you solled a {item_name}")
    def sell_discounted (self, item_name,price,discount):
        self.revenue += price*(1-discount)
    def daily_summary(self):
        print(f"{self.name} | Daily revenue: {self.revenue}$")

#question 5:
class Drink:
    def __init__(self, name, base_price, size):
        self.name = name
        self.base_price = base_price
        self.size = size
    def final_price (self):
        if self.size == "small":
            return self.base_price
        if self.size == "medium":
            return self.base_price * 1.3
        else:
            return self.base_price * 1.6
       
# question 6
class Shift:
    def __init__(self, barista_name,start_hour,end_hour,drinks_target):
        self.barista_name = barista_name
        self.start_hour = start_hour
        self.end_hour - end_hour
        self.drinks_target = drinks_target
    
    def duration(self):
        return self.end_hour - self.start_hour
    
    def drinks_per_hour(self):
        return self.drinks_targets // self.duration()
    
    def is_long_shift(self):
        if self.duration() > 6:
            return True
    
    def describe (self):
        print (f"Barista: {self.barista_name} | Hours: {self.duration()} | Target: {self.drinks_target} | Per hour: {self.drinks_per_hour} | Long shift: {self.ls_long_shift}")

# question 7
class Menuitem:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        
class HappyHour:
    def __init__(self, start_hour,end_hour,discount_percent):
        self.start_hour = start_hour
        self.end_hour = end_hour
        self.discount_percent = discount_percent
    
    def is_active(self, current_hour):
        if self.start_hour <= current_hour <self.end_hour:
            return True
        
    def discounted_price(self, item):
        return item.price * (1-self.discount_percent/100)
    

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
class Menuitem:
    def __init__(self, name,price, category):
        self.name = name
        self.price = price
        self.category = category
    
class Menu:
    def init__ (self):
         self.items = []

    def add_item(self,item):
       self.items.append(item) 
    
    def find_by_name(self,name):
        if name in self.items:
            return name
        
    def filter_by_category (self, category):
        matching_items = filter (lambda item: item.category == category , slef.items)
    
    def cheapest (self):
        cheapest = self.items[0]
        for item in range (1, len (self.items) -1):
            if item.price > cheapest.price:
                cheapest = item
        return cheapest
           
    def most_expensive (self):
        expensive = self.items[0]
        for item in range (1, len (self.items) -1):
            if item.price < expensive.price:
                expensive = item
        return expensive
    
    def average_price (self):
        sum = 0
        for item in self.items:
            sum += item.price
        return sum / len(self.items)


# question 10
class Table:
    def __init__(self,table_number,seats):
        self.table_number = table_number
        self.seats = seats
        self.is_occupied = False
        self.current_order = None
    
    def seat_customers (self,count):
        if self.is_occupied == False and self.seats >= count:
            self.is_occupied = True
        else:
            print (" you cannot be seated at this table")
        
    def take_order (self, order_text):
        if self.is_occupied == True:
            self.current_order = order_text
        else:
            print ("no customers seated")
    
    def bill_out (self):
        print (f"your order is: {self.current_order}")
        self.is_occupied = False
        self.current_order = None
    
    def status (self):
        print (f"Table number: {self.table_number}\nSeats: {self.seats}\nIs occupied: {self.is_occupied}\nCurrent Order: {self.current_order}")
    