import sys


def inventory_system() -> None:
    items = dict()
    print("\n=== Inventory System Analysis ===")
    if len(sys.argv) == 1:
        print("No arguments provided!")

    for arg in sys.argv[1:]:
        name, qty = arg.split(':')
        qty = int(qty)
        items[name] = items.get(name, 0) + qty
    print(f"Total items in inventory:{sum(items.values())}")
    print(f"Unique item types: {len(items)}")

    print("\n=== Current Inventory ===")
    total = sum(items.values())
    for item, qty in items.items():
        percent = (qty / total) * 100
        unit_text = "unit" if qty == 1 else "units"
        print(f"{item}: {qty} {unit_text} ({percent:.1f}%)")

    print("\n=== Inventory Statistics ===")
    max_qty = max(items.values())
    most_abundant = [item for item, qty in items.items() if qty == max_qty]
    min_qty = min(items.values())
    least_abundant = [item for item, qty in items.items() if qty == min_qty]
    print(f"Most abundant: {most_abundant} ({max_qty}"
          f"{'unit'if max_qty == 1 else 'units'})")
    print(f"Least abundant: {least_abundant} ({min_qty}"
          f"{'unit'if min_qty == 1 else 'units'})")

    print("\n=== Item Categories ===")
    categories = {
        "Moderate": {item: qty for item, qty in items.items() if qty >= 5},
        "Scarce": {item: qty for item, qty in items.items() if qty < 5}
        }
    for cat, element in categories.items():
        print(f"{cat}: {element}")

    print("\n=== Management Suggestions ===")
    restock = [item for item, qty in items.items() if qty <= 1]
    print(f"Restock needed:{restock}")

    print("\n=== Dictionary Properties Demo ===")
    dict_key = [item for item, qty in items.items()]
    dict_value = [qty for item, qty in items.items()]
    print(f"Dictionary keys: {dict_key}")
    print(f"Dictionary values: {dict_value}")
    print(f"Sample lookup - 'sword' in inventory: {"sword" in items}")


if __name__ == "__main__":
    inventory_system()
