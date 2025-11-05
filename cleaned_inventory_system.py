"""
Inventory System - Cleaned and Secure Version

This script manages an inventory using safe file operations,
logging, and proper error handling.
"""

import json
import logging
from typing import Dict, List

# ---------------------- CONFIGURE LOGGING ----------------------
logging.basicConfig(
    filename='inventory.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


class Inventory:
    """Class-based wrapper for inventory data and operations."""
    def __init__(self) -> None:
        self.stock_data: Dict[str, int] = {}

    # ---------------------- CORE METHODS ----------------------
    def add_item(self, item: str, qty: int) -> None:
        """Add items to inventory."""
        if not isinstance(item, str) or not isinstance(qty, int):
            logging.warning(
                "Invalid input: item must be str, qty must be int."
            )
            return

        if item in self.stock_data:
            self.stock_data[item] += qty
        else:
            self.stock_data[item] = qty

        logging.info("Added %d of %s", qty, item)

    def remove_item(self, item: str, qty: int) -> None:
        """Remove items from inventory if they exist."""
        if item not in self.stock_data:
            logging.warning(
                "Attempted to remove non-existent item from inventory: %s",
                item
            )
            return

        self.stock_data[item] -= qty
        logging.info("Removed %d of %s", qty, item)

    def get_stock(self, item: str) -> int:
        """Return current stock of a given item."""
        return self.stock_data.get(item, 0)

    def get_low_stock(self, threshold: int = 5) -> List[str]:
        """Return a list of items below a stock threshold."""
        return [i for i, q in self.stock_data.items() if q < threshold]

    # ---------------------- FILE HANDLING ----------------------
    def save_data(self, filename: str = "inventory_data.json") -> None:
        """Save inventory data to a JSON file safely."""
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(self.stock_data, f, indent=4)
            logging.info("Inventory data saved successfully.")
        except (OSError, TypeError) as e:
            logging.error("Error saving inventory data: %s", e)

    def load_data(self, filename: str = "inventory_data.json") -> None:
        """Load inventory data from JSON file."""
        try:
            with open(filename, "r", encoding="utf-8") as f:
                self.stock_data = json.load(f)
            logging.info("Inventory data loaded successfully.")
        except (FileNotFoundError, json.JSONDecodeError) as e:
            logging.warning("Error loading data: %s", e)
            self.stock_data = {}

    # ---------------------- REPORTING ----------------------
    def print_report(self) -> None:
        """Prints formatted inventory report."""
        print("Items Report")
        for item, qty in self.stock_data.items():
            print(f"{item} -> {qty}")


# ---------------------- MAIN EXECUTION ----------------------
def main() -> None:
    """Main function to demonstrate the Inventory system."""
    inventory = Inventory()

    inventory.add_item("apple", 10)
    inventory.add_item("banana", -2)
    inventory.add_item(123, "invalid")  # invalid input
    inventory.remove_item("apple", 3)
    inventory.remove_item("orange", 1)  # does not exist

    print("Apple stock:", inventory.get_stock("apple"))
    print("Low items:", inventory.get_low_stock())

    inventory.save_data()
    inventory.load_data()
    inventory.print_report()


if __name__ == "__main__":
    main()
