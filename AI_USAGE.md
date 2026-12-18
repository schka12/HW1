# AI Usage Report

## Tools Used

[ChatGPT]

## How AI Was Used

[Used to generate 2 extra items for inventory.txt, had it help me create def update_quantity(inventory): and def save_inventory(inventory, filename):]

## Example Prompts

[create 2 additional inventory items onto 
Laptop Charger|Electronics|8
Printer Paper|Office Supplies|25
Dry-Erase Markers|Classroom Supplies|4

formatted in the same way]

## Suggestions Accepted

[HDMI Cable|Electronics|12
Notebook|Classroom Supplies|15

        inventory[number - 1]["quantity"] = quantity
        print(f"{inventory[number - 1]['name']} quantity updated to {quantity}.")
        save_inventory(inventory, INVENTORY_FILE)

            file.write(
                f"{item['name']}|{item['category']}|{item['quantity']}\n"
]

## Suggestions Rejected or Modified

[]

## Verification

[Visually and through testing the app.]

## Code Understanding

[       inventory[number - 1]["quantity"] = quantity          ## Starts at index 0 and takes the items current quantity
        print(f"{inventory[number - 1]['name']} quantity updated to {quantity}.")       ## Displays the item and it's new quantity
        save_inventory(inventory, INVENTORY_FILE)         ## Saves the change

                    file.write(     ## Writes to the file
                f"{item['name']}|{item['category']}|{item['quantity']}\n"      ## Writes the name, category, and quantity to the file
]