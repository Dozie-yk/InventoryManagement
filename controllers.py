"""
Controller module.

Contains the business logic of the application.
"""

from models import InventoryItem


def calculate_total_stock(items: list[InventoryItem]) -> float:
    """
    Calculates total inventory value.
    """

    return sum(item.total_value() for item in items)



def average_price(items: list[InventoryItem]) -> float:
    """
    Calculates average item price.
    """

    if not items:
        return 0

    return sum(item.price for item in items) / len(items)



def highest_item(items: list[InventoryItem]) -> InventoryItem:
    """
    Returns item with highest stock value.
    """

    return max(items, key=lambda item: item.total_value())



def lowest_item(items: list[InventoryItem]) -> InventoryItem:
    """
    Returns item with lowest stock value.
    """

    return min(items, key=lambda item: item.total_value())