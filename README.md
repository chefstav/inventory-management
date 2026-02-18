# Spice Blend Inventory Manager

A lightweight Python tool for inventory management in spice blend manufacturing.

## What it does

- Stores inventory amounts for individual spices/ingredients.
- Lets you add or update recipes with per-batch ingredient usage.
- Calculates final inventory after producing a chosen number of batches per recipe.

## Quick start

1. Create three JSON files:

### `inventory.json`

```json
{
  "paprika": 100,
  "garlic": 50,
  "cumin": 40
}
```

### `recipes.json`

```json
{
  "smoky_rub": {
    "paprika": 5,
    "garlic": 2
  },
  "cumin_mix": {
    "cumin": 3,
    "garlic": 1
  }
}
```

### `batches.json`

```json
{
  "smoky_rub": 8,
  "cumin_mix": 4
}
```

2. Run:

```bash
python inventory_manager.py --inventory inventory.json --recipes recipes.json --batches batches.json
```

3. The command prints the final remaining inventory as JSON.

## Run tests

```bash
python -m unittest discover -s tests
```
