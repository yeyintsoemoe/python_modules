#! /usr/bin/env python3
import sys


def main() -> None:
    inventory: dict[str, int] = {}
    print("=== Inventory System Analysis ===")
    for arg in sys.argv[1:]:
        try:
            key, quantity = arg.split(":")
            if key == "":
                raise ValueError("empty name")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue
        if key in inventory:
            print(f"Redundant item '{key}' - discarding")
            continue
        try:
            inventory[key] = int(quantity)
        except ValueError as e:
            print(f"Quantity error for '{key}': {e}")
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: "
          f"{total}")

    if total == 0:
        print("No quantities to analyze")
    else:
        most = ""
        least = ""
        for key in inventory:
            print(f"Item {key} represents "
                  f"{round((inventory[key] / total) * 100, 1)}%")
            if most == "" or inventory[key] > inventory[most]:
                most = key
            if least == "" or inventory[key] < inventory[least]:
                least = key
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")

        inventory["magic_item"] = 1
        print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
