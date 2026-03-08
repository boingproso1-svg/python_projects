"""
Inventory Management System
DS 3850 - Thursday Project
Andrew(Anh) Nguyen
"""
inventory=[]    
def display_menu():
    print("\n" + "="*40)
    print(" INVENTORY MANAGEMENT SYSTEM")
    print("="*40)
    print("1. View all products")
    print("2. Add new product")
    print("3. Update quantity")
    print("4. Search product")
    print("5. Remove product")
    print("6. Calculate inventory value")
    print("7. Low stock alert")
    print("8. Exit")
    print("="*40)
#Function to view product 
def view_all_product(inventory):
    """Display all product in formatted table"""

    if len(inventory)==0:
        print("The inventory is empty")
    else:
        for product in inventory:
            print(product)
 #Function to add product
def add_product(inventory):
    """Add new product to inventory"""

    name=input("Add name of product:")
    category=input("Enter category:")
    quantity=int(input("Enter quantity:"))
    price=float(input("Enter price:"))
    product={"name":name,"category":category,"quantity":quantity,"price":price}
    inventory.append(product)
    print("Product added")
#Funcrion to add quantity
def update_quantity(inventory):
    """Update quantity for existing product"""
    name=input("Enter product name to add:")
    for product in inventory:
        if name==product["name"]:
            new_quantity=int(input("Enter a new quantity:"))
            new_quantity=product["quantity"]
            print("New quantity have added!")
            return
    print("Product not found!")
#search product
def search_product(inventory):
    """Search and display product by name"""    
    name=input("Search product:")
    for product in inventory:
        if name==product["name"]:
            print(product)
            return
        print("Product not found!")
#remove product
def remove_product(inventory):
    """Remove product from inventory"""
    name=input("Enter product you want to remove:")
    for product in inventory:
        if name==product["name"]:
            inventory.remove(product)
            print("Product removed!")
            return
    print("Product not found!")
#Calculate inventory value
def calculate_inventory_value(inventory):
    """Return total value of all inventory"""
    total=0
    for product in inventory:
        total += product["quantity"]*product["price"]
    print(f"Total invetory value:{total:.2f}")
#low stock alert
def low_stock_alert(inventory, threshold=5):
    """Display products below threshold quantity"""
    for product in inventory:
        if product["quantity"]<5:
            print(product)
 #Display menu
while True:
    display_menu()
    choice = input("\nChoice: ")
    if choice == "8":
        print("\nThank you for using Inventory Manager!")
        break
    elif choice=="1":
        view_all_product(inventory)
    elif choice=="2":
        add_product(inventory)
    elif choice=="3":
        update_quantity(inventory)
    elif choice=="4":
        search_product(inventory)
    elif choice=="5":
        remove_product(inventory)
    elif choice=="6":
        calculate_inventory_value(inventory)
    elif choice=="7":
        low_stock_alert(inventory)
    else:
        print("Enter choice 1-8")
    
            

    





     