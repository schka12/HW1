"""
Inventory Manager
CPS310 - HW1
Author: Kaden Schuelke
"""
INVENTORY_FILE = "inventory.txt"
def load_inventory(filename):
    inventory = []
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    name, category, quantity = line.split("|")
                    item = {
                        "name": name,
                        "category": category,
                        "quantity": int(quantity)
                    }
                    inventory.append(item)
    except FileNotFoundError:
        return []
    return inventory
def save_inventory(inventory, filename):
    with open(filename, "w") as file:
        for item in inventory:
            file.write(
                f"{item['name']}|{item['category']}|{item['quantity']}\n"
            )
def view_inventory(inventory):
    if not inventory:
        print("No inventory items found.")
        return
    print("Inventory:")
    number = 1
    for item in inventory:
        print(f"{number}. {item['name']} | {item['category']} | Quantity: {item['quantity']}")
        number += 1
def add_item(inventory):
    name = input("Enter the item name: ").strip()
    if not name:
        print("Item name cannot be empty.")
        return
    if "|" in name:
        print("Item name cannot contain |.")
        return
    for item in inventory:
        if item["name"].lower() == name.lower():
            print("An item with that name already exists.")
            return
    category = input("Enter the category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return
    if "|" in category:
        print("Category cannot contain |.")
        return
    try:
        quantity = int(input("Enter the quantity: "))
        if quantity < 0:
            print("Quantity must be a nonnegative whole number.")
            return
    except ValueError:
        print("Quantity must be a nonnegative whole number.")
        return
    item = {
        "name": name,
        "category": category,
        "quantity": quantity
    }
    inventory.append(item)
    save_inventory(inventory, INVENTORY_FILE)
    print("Item added successfully.")
def update_quantity(inventory):
    if not inventory:
        print("No inventory items found.")
        return
    view_inventory(inventory)
    try:
        number = int(input("Enter the item number to update: "))
        if number < 1 or number > len(inventory):
            print("Invalid item number.")
            return
        quantity = int(input("Enter the new quantity: "))
        if quantity < 0:
            print("Quantity must be a nonnegative whole number.")
            return
        inventory[number - 1]["quantity"] = quantity
        print(f"{inventory[number - 1]['name']} quantity updated to {quantity}.")
        save_inventory(inventory, INVENTORY_FILE)
    except ValueError:
        print("Please enter a valid whole number.")
def remove_item(inventory):
    if not inventory:
        print("No inventory items found.")
        return
    view_inventory(inventory)
    try:
        number = int(input("Enter the item number to remove: "))
        if number < 1 or number > len(inventory):
            print("Invalid item number.")
            return
        item = inventory.pop(number - 1)
        print(f"Item removed: {item['name']}")
        save_inventory(inventory, INVENTORY_FILE)
    except ValueError:
        print("Please enter a valid item number.")
def search_inventory(inventory):
    search = input("Enter an item name to search: ").strip().lower()
    if not search:
        print("Search cannot be empty.")
        return
    found = False
    for item in inventory:
        if search in item["name"].lower():
            print(f"{item['name']} | {item['category']} | Quantity: {item['quantity']}")
            found = True
    if not found:
        print("No inventory items matched your search.")
        if not inventory:
            print("No inventory items found.")
            return
def display_summary(inventory):
    categories = {}
    total = 0
    low_stock = 0
    for item in inventory:
        total += item["quantity"]
        if item["quantity"] < 5:
            low_stock += 1
        category = item["category"].lower()
        if category in categories:
            categories[category][1] += 1
        else:
            categories[category] = [item["category"], 1]
    print("Inventory Summary")
    print(f"Unique items: {len(inventory)}")
    print(f"Total quantity: {total}")
    print(f"Low-stock items: {low_stock}")
    print("Items by category:")
    for category, count in categories.values()
        print(f"{category}: {count}")
def display_menu():
    print("Inventory Manager")
    print("1. View inventory")
    print("2. Add item")
    print("3. Update item quantity")
    print("4. Remove item")
    print("5. Search inventory")
    print("6. View inventory summary")
    print("7. Exit")
def main():
    inventory = load_inventory(INVENTORY_FILE)
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            view_inventory(inventory)
        elif choice == "2":
            add_item(inventory)
        elif choice == "3":
            update_quantity(inventory)
        elif choice == "4":
            remove_item(inventory)
        elif choice == "5":
            search_inventory(inventory)
        elif choice == "6":
            display_summary(inventory)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")
if __name__ == "__main__":
    main()