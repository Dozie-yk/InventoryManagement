from inventory import inventory
from utils.helpers import highest_stock_item, lowest_stock_item


def calculate_total_stock_value(items):
    """
    Calculates the total value of all inventory items.
    Returns 0 if the inventory list is empty.
    """
    if not items:
        return 0

    return sum(item["quantity"] * item["price"] for item in items)


def average_price(items):
    """
    Calculates the average price of all inventory items.
    Returns 0 if the inventory list is empty.
    """
    if not items:
        return 0

    return sum(item["price"] for item in items) / len(items)


print("=" * 55)
print("          INVENTORY MANAGEMENT REPORT")
print("=" * 55)

for item in inventory:
    total = item["quantity"] * item["price"]

    print(
        f"{item['item_name']:<12}"
        f"Qty: {item['quantity']:<3}"
        f"Price: ${item['price']:<5}"
        f"Value: ${total}"
    )

print()

highest = highest_stock_item(inventory)
lowest = lowest_stock_item(inventory)

print(
    f"Highest Stock Value : "
    f"{highest['item_name']}"
)

print(
    f"Lowest Stock Value : "
    f"{lowest['item_name']}"
)

print()

print(
    f"Total Inventory Value: "
    f"${calculate_total_stock_value(inventory)}"
)

print(
    f"Average Item Price: "
    f"${average_price(inventory):.2f}"
)

print("=" * 55)
print("Inventory analysis completed successfully.")
print("=" * 55)