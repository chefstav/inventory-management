from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict
import argparse
import json


@dataclass
class InventoryManager:
    """Manage spice inventory, recipe definitions, and production planning."""

    inventory: Dict[str, float] = field(default_factory=dict)
    recipes: Dict[str, Dict[str, float]] = field(default_factory=dict)

    def add_ingredient(self, name: str, quantity: float) -> None:
        """Add a new ingredient to inventory or increase the quantity if it exists."""
        if quantity < 0:
            raise ValueError("Quantity must be zero or positive.")
        normalized = name.strip().lower()
        if not normalized:
            raise ValueError("Ingredient name cannot be empty.")
        self.inventory[normalized] = self.inventory.get(normalized, 0.0) + quantity

    def add_recipe(self, recipe_name: str, ingredients_per_batch: Dict[str, float]) -> None:
        """Register a recipe and the amount of each ingredient used per batch."""
        normalized_recipe_name = recipe_name.strip().lower()
        if not normalized_recipe_name:
            raise ValueError("Recipe name cannot be empty.")
        if not ingredients_per_batch:
            raise ValueError("A recipe must have at least one ingredient.")

        normalized_recipe: Dict[str, float] = {}
        for ingredient, amount in ingredients_per_batch.items():
            normalized_ingredient = ingredient.strip().lower()
            if not normalized_ingredient:
                raise ValueError("Ingredient names in recipes cannot be empty.")
            if amount <= 0:
                raise ValueError("Recipe ingredient amounts must be greater than zero.")
            normalized_recipe[normalized_ingredient] = amount

        self.recipes[normalized_recipe_name] = normalized_recipe

    def calculate_final_inventory(self, batches_produced: Dict[str, int]) -> Dict[str, float]:
        """Return remaining inventory after producing the requested batches for each recipe."""
        remaining_inventory = dict(self.inventory)

        for recipe_name, batches in batches_produced.items():
            normalized_recipe_name = recipe_name.strip().lower()
            if normalized_recipe_name not in self.recipes:
                raise KeyError(f"Recipe '{recipe_name}' is not defined.")
            if batches < 0:
                raise ValueError("Batch counts must be zero or positive.")

            recipe = self.recipes[normalized_recipe_name]
            for ingredient, amount_per_batch in recipe.items():
                required_amount = amount_per_batch * batches
                current_amount = remaining_inventory.get(ingredient, 0.0)
                if current_amount < required_amount:
                    raise ValueError(
                        f"Insufficient inventory for '{ingredient}': "
                        f"required {required_amount}, available {current_amount}."
                    )
                remaining_inventory[ingredient] = current_amount - required_amount

        return remaining_inventory


def _load_json(path: str) -> Dict:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def run_cli() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Calculate final spice inventory after producing batches of blend recipes."
        )
    )
    parser.add_argument("--inventory", required=True, help="Path to inventory JSON file.")
    parser.add_argument("--recipes", required=True, help="Path to recipes JSON file.")
    parser.add_argument("--batches", required=True, help="Path to batches JSON file.")
    args = parser.parse_args()

    manager = InventoryManager()

    inventory_data = _load_json(args.inventory)
    for ingredient, quantity in inventory_data.items():
        manager.add_ingredient(ingredient, float(quantity))

    recipes_data = _load_json(args.recipes)
    for recipe_name, recipe_ingredients in recipes_data.items():
        manager.add_recipe(recipe_name, {k: float(v) for k, v in recipe_ingredients.items()})

    batches_data = _load_json(args.batches)
    final_inventory = manager.calculate_final_inventory(
        {k: int(v) for k, v in batches_data.items()}
    )

    print(json.dumps(final_inventory, indent=2, sort_keys=True))


if __name__ == "__main__":
    run_cli()
