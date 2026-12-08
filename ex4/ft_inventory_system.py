import sys


def inven() -> dict[str, int]:
    av_items = sys.argv
    inventory: dict[str, int] = {}
    for ai in av_items[1:]:
        if ":" in ai:
            try:
                items, count = ai.split(":")
            except ValueError as e:
                print(f"Error - invalid parameter '{ai}'", e)
                continue
            if items in inventory:
                print(f"Redundant item '{items}' - discarding")
                continue
            else:
                try:
                    if int(count) > 0:
                        inventory[items] = int(count)
                    else:
                        print("value can't less than zero")
                except ValueError as e:
                    print(f"Quantity error for '{items}':", e)
        else:
            print(f"Error - invalid parameter '{ai}'")

    return inventory


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    show_inven = inven()
    if len(show_inven) == 0:
        print("Invalid syntax Ex. <sword:5><shield:3>")
    else:
        print(f"Got inventory: {show_inven}")
        print(f"Item list: {list(show_inven.keys())}")
        sum_items = sum(show_inven.values())
        max_name = ""
        max_values = 0
        min_name = list(show_inven.keys())[0]
        min_values = list(show_inven.values())[0]
        print(f"Total quantity of the {len(show_inven)} "
              f"items: {sum_items}")
        for in_key in show_inven:
            share = show_inven[in_key] / sum_items * 100
            print(f"Item {in_key} represents {round(share, 1)}%")
        for max in show_inven:
            if show_inven[max] > max_values:
                max_name = max
                max_values = show_inven[max]
        for min in show_inven.keys():
            if show_inven[min] < min_values:
                min_name = min
                min_values = show_inven[min]
        print(f"Item most abundant: {max_name} with quantity {max_values}")
        print(f"Item least abundant: {min_name} with quantity {min_values}")
        show_inven.update({"magic_item": 1})
        print(f"Updated inventory: {show_inven}")
