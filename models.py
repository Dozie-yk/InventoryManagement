"""
Models module for Inventory Management System.

Contains the data structures used by the application.
"""

from dataclasses import dataclass


@dataclass
class InventoryItem:
    """
    Represents a single inventory item.
    """

    item_name: str
    quantity: int
    price: float

    def total_value(self) -> float:
        """
        Calculates the total value of this inventory item.
        """

        return self.quantity * self.price