"""
Project 138: Recipe Serving Scaler
Concepts: dictionaries with numeric units, proportionality calculation, format strings.
"""
SAMPLE_RECIPE = {
    "name": "Classic Pancakes",
    "base_servings": 4,
    "ingredients": [
        {"item": "All-purpose flour", "amount": 2.0, "unit": "cups"},
        {"item": "Milk", "amount": 1.5, "unit": "cups"},
        {"item": "Eggs", "amount": 2.0, "unit": "large"},
        {"item": "Baking powder", "amount": 2.0, "unit": "tsp"},
        {"item": "Melted butter", "amount": 3.0, "unit": "tbsp"},
        {"item": "Sugar", "amount": 2.0, "unit": "tbsp"}
    ]
}

def scale_recipe(recipe, target_servings):
    scale_factor = target_servings / recipe["base_servings"]
    print(f"\nScaling '{recipe['name']}' from {recipe['base_servings']} to {target_servings} servings:")
    print("-" * 45)
    for ing in recipe["ingredients"]:
        scaled = ing["amount"] * scale_factor
        print(f" • {scaled:5.2f} {ing['unit']:<8} {ing['item']}")
    print("-" * 45)

def main():
    print("=== RECIPE SCALER TOOL ===")
    print(f"Current Recipe: {SAMPLE_RECIPE['name']} (Default: {SAMPLE_RECIPE['base_servings']} servings)")
    target = float(input("How many servings would you like to prepare?: ") or 6)
    scale_recipe(SAMPLE_RECIPE, target)

if __name__ == "__main__":
    main()
