"""
Helper functions for inventory analysis.
"""
def highest_stock_item(items):
    """
    Returns the item with the highest total stock value.
    """

    return max(
        items,
        key=lambda item: item["quantity"] * item["price"]
    )


def lowest_stock_item(items):
    """
    Returns the item with the lowest total stock value.
    """

    return min(
        items,
        key=lambda item: item["quantity"] * item["price"]
    )