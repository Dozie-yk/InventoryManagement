"""
Main application file.

Responsible only for displaying output.
"""


from models import InventoryItem

from controllers import (
    calculate_total_stock,
    average_price,
    highest_item,
    lowest_item
)

from database import (
    create_table,
    insert_inventory,
    get_inventory
)

from inventory import inventory_data



# Create database table
create_table()


# Insert inventory data into SQLite
insert_inventory(inventory_data)



# Load inventory from database

rows = get_inventory()


inventory = [

    InventoryItem(
        item_name=row[0],
        quantity=row[1],
        price=row[2]
    )

    for row in rows

]



print("=" * 55)
print("       INVENTORY MANAGEMENT REPORT")
print("=" * 55)



for item in inventory:

    print(
        f"{item.item_name:<12}"
        f"Qty: {item.quantity:<3}"
        f"Price: ${item.price}"
    )


print()


highest = highest_item(inventory)

lowest = lowest_item(inventory)


print(
    f"Highest Stock Item: {highest.item_name}"
)


print(
    f"Lowest Stock Item: {lowest.item_name}"
)


print()


print(
    f"Total Inventory Value: "
    f"${calculate_total_stock(inventory)}"
)


print(
    f"Average Item Price: "
    f"${average_price(inventory):.2f}"
)


print("=" * 55)
print("Application completed successfully.")
print("=" * 55)