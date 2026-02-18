import unittest

from inventory_manager import InventoryManager


class InventoryManagerTests(unittest.TestCase):
    def test_add_ingredient_accumulates_quantity(self) -> None:
        manager = InventoryManager()

        manager.add_ingredient("Paprika", 10)
        manager.add_ingredient("paprika", 2.5)

        self.assertEqual(manager.inventory["paprika"], 12.5)

    def test_add_recipe_and_calculate_remaining_inventory(self) -> None:
        manager = InventoryManager()
        manager.add_ingredient("Paprika", 50)
        manager.add_ingredient("Garlic", 30)
        manager.add_recipe("Classic Rub", {"Paprika": 4, "Garlic": 2})

        final_inventory = manager.calculate_final_inventory({"Classic Rub": 5})

        self.assertEqual(final_inventory["paprika"], 30)
        self.assertEqual(final_inventory["garlic"], 20)

    def test_calculate_inventory_raises_for_insufficient_stock(self) -> None:
        manager = InventoryManager()
        manager.add_ingredient("Cumin", 3)
        manager.add_recipe("Cumin Blast", {"Cumin": 2})

        with self.assertRaises(ValueError):
            manager.calculate_final_inventory({"Cumin Blast": 2})

    def test_calculate_inventory_raises_for_unknown_recipe(self) -> None:
        manager = InventoryManager()

        with self.assertRaises(KeyError):
            manager.calculate_final_inventory({"Missing Recipe": 1})


if __name__ == "__main__":
    unittest.main()
