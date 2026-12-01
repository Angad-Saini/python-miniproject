# Restaurant Billing System
# Develop a billing application that displays a menu, accepts food orders, 
# calculates the bill and generates a final receipt.
from datetime import datetime

GST_RATE = 0.05

MENU_ITEMS = {
    'Biryani': 299,
    'Water': 20,
    "Dal Tadka": 150,
    "Butter Chicken": 399,
    "Butter Naan": 60,
}

class Bill:
    def __init__(self, customer_name, customer_mobile_no):
        self.cName = customer_name
        self.cNumber = customer_mobile_no
        self.items = {}

    def AddItem(self, item_name, item_price, item_quantity):
        if item_name in self.items:
            self.items[item_name]["quantity"] += item_quantity
        else:
            self.items[item_name] = {"price": item_price, "quantity": item_quantity}

    def RemoveItem(self, item_name):
        if item_name in self.items:
            del self.items[item_name]
            return True
        print("Item not found.")
        return False

    def DecreaseQuantity(self,item_name, quantity):
        if item_name not in self.items:
            print("Invalid Item")
            return False
        if quantity <= 0:
            print("Quantity must be positive")
            return False
        current = self.items[item_name]["quantity"]
        if quantity >= current:
            del self.items[item_name]
        else:
            self.items[item_name]["quantity"] -= quantity
        return True

    def IncreaseQuantity(self, item_name, quantity):
        if item_name not in self.items:
            print("Invalid Item")
            return False
        if quantity <= 0:
            print("Quantity must be positive")
            return False    
        else:
            self.items[item_name]["quantity"] += quantity
            return True

    def GetItems(self):
        return self.items

    def SubTotal(self):
        return sum(d['price'] * d['quantity'] for d in self.items.values())

    def Gst(self):
        return round(self.SubTotal() * GST_RATE, 2)

    def Total(self):
        return round(self.SubTotal() + self.Gst(), 2)

    def Receipt(self):
        width = 47 

        # Get the numbers once
        subtotal = self.SubTotal()
        gst = self.Gst()
        total = self.Total()

        lines = []

        # --- Header ---
        lines.append("=" * width)
        lines.append("MY RESTAURANT".center(width))
        lines.append("=" * width)

        # --- Customer details ---
        lines.append(f"Date     : {datetime.now():%d-%m-%Y %H:%M}")
        lines.append(f"Customer : {self.cName}")
        lines.append(f"Mobile   : {self.cNumber}")
        lines.append("-" * width)

        # --- Column titles ---
        lines.append(f"{'Item':<20}{'Qty':>5}{'Price':>10}{'Amount':>12}")
        lines.append("-" * width)

        # --- One line per ordered item ---
        for item_name in self.items:
            price = self.items[item_name]["price"]
            quantity = self.items[item_name]["quantity"]
            amount = price * quantity

            lines.append(f"{item_name:<20}{quantity:>5}{price:>10}{amount:>12.2f}")

        # --- Totals ---
        lines.append("-" * width)
        lines.append(f"{'Subtotal':<35}{subtotal:>12.2f}")
        lines.append(f"{'GST (5%)':<35}{gst:>12.2f}")
        lines.append("=" * width)
        lines.append(f"{'TOTAL':<35}{total:>12.2f}")
        lines.append("=" * width)

        # --- Footer ---
        lines.append("Thank you! Visit again.".center(width))

        return "\n".join(lines)

def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number")

def show_menu():
    numbered = {}
    i = 1
    for key, value in MENU_ITEMS.items():
        print(f"{i}: {key}, {value}")
        numbered[i] = (key, value)
        i += 1
    return numbered

def show_order(bill):
    numbered = {}
    i = 1
    for key, value in bill.GetItems().items():
        print(f"{i}: {key} - ₹{value["price"]} x {value["quantity"]}")
        numbered[i] = (key, value)
        i += 1
    return numbered 
    

if __name__ == "__main__":


    print("=================== Restaurant Billing System ===================")

    while True:
        cName = input("Enter Customer Name: ").strip()
        cNumber = input("Enter Mobile Number: ").strip()

        if cName and cNumber.isdigit() and len(cNumber) == 10:
            b = Bill(cName, cNumber)
            break
        print("Incorrect name or number")
        
    while True:


        print("=================== Select ===================")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. Decrease Quantity")
        print("4. Increase Quantity")
        print("5. See Orders")
        print("6. Generate Bill and Exit")

        choice = read_int("Choice: ")

        # ======================= ADD ITEM =======================
        if choice == 1:
            print("Select Item")
            numbered = show_menu() 
            n = read_int("Item Number: ")
            qnty = read_int("Enter Quantity: ")
            if n in numbered and qnty > 0:
                name, price = numbered[n]
                b.AddItem(name, price, qnty)
                print(f"Added Item: {name}: {qnty}")
            else:
                print("Invalid item or quantity")

        # ======================= REMOVE ITEM =======================
        elif choice == 2:
            if not b.GetItems():
                print("No items in the order yet.")
                continue

            print("Select Item")
            numbered = show_order(b) 

            n = read_int("Item Number: ") 

            if n in numbered:
                name, price = numbered[n]
                b.RemoveItem(name)
                print(f"Item Removed: {name}")
            else:
                print("Invalid Item")

        # ======================= Decrease Quantity =======================
        elif choice == 3:
            if not b.GetItems():
                print("No items in the order yet.")
                continue

            print("Select Item")
            numbered = show_order(b)            

            n = read_int("Item Number: ")
            qnty = read_int("Quantity to reduce: ")

            if n in numbered and qnty > 0:
                name, price = numbered[n]
                b.DecreaseQuantity(name, qnty)
                print(f"Item Decreased: {name} by {qnty}")
            else:
                print("Invalid Item")

        # ======================= INCREASE Quantity =======================
        elif choice == 4:
            if not b.GetItems():
                print("No items in the order yet.")
                continue

            print("Select Item")
            numbered = show_order(b)

            n = read_int("Item Number: ")
            qnty = read_int("Quantity to increase: ")

            if n in numbered and qnty > 0:
                name, price = numbered[n]
                b.IncreaseQuantity(name, qnty)
                print(f"Item Increased: {name} by {qnty}")
            else:
                print("Invalid Item")

        # ======================= SEE ORDERS ======================= 
        elif choice == 5:
            print("============== Items ==============") 
            show_order(b)
             
        elif choice == 6:
            if not b.GetItems():
                print("No items have been ordered.")
                continue
            receipt = b.Receipt()
            print(receipt)

            with open(f"receipt_{b.cNumber}.txt", "w", encoding="utf-8") as f:
                f.write(receipt)
                break

        else:
            print("Unknown option.")